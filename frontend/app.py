import streamlit as st
import fitz

from backend.services.gemini_extractor import extract_shipment_details

from backend.services.shipment_services import (
    validate_shipment,
    create_shipment,
    add_shipment
)

st.set_page_config(
    page_title="FreightFlow AI",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 FreightFlow AI")
st.subheader("Intelligent Logistics Order Processing")

# Temporary storage for orders
if "orders" not in st.session_state:
    st.session_state.orders=[]

if "pending_shipment" not in st.session_state:
    st.session_state.pending_shipment = None

st.sidebar.title("Navigation")

page=st.sidebar.radio(
    "Select a page",
    ["Dashboard","Upload Order","Order History"]
)

#Dashboard
if page=="Dashboard":
    st.header("Dashboard")

    col1,col2,col3 =st.columns(3)

    col1.metric("Total Orders",len(st.session_state.orders))

    col2.metric("Pending Approval", 0)
    col3.metric("Processed Orders",len(st.session_state.orders))

    st.info(
        "Upload a customer order document to begin. "
    )

# upload order
elif page == "Upload Order":

    st.header("Upload Customer Order")

    uploaded_file = st.file_uploader(
        "Upload PDF or TXT order document",
        type=["pdf", "txt"]
    )

    if uploaded_file is not None:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("Extract Shipment Details"):

            try:
                # Read document
                if uploaded_file.name.lower().endswith(".pdf"):

                    document = fitz.open(
                        stream=uploaded_file.read(),
                        filetype="pdf"
                    )

                    document_text = ""

                    for page_number in range(len(document)):
                        document_text += document[page_number].get_text()

                    document.close()

                else:
                    document_text = uploaded_file.read().decode(
                        "utf-8",
                        errors="replace"
                    )

                if not document_text.strip():
                    st.error("No readable text found in the document.")

                else:
                    with st.spinner("Gemini is extracting shipment details..."):

                        extracted_data = extract_shipment_details(
                            document_text
                        )

                    st.session_state.pending_shipment = extracted_data

                    st.success("Shipment information extracted!")

            except Exception as e:
                st.error(f"Extraction failed: {e}")

    # DISPLAY EXTRACTED INFORMATION
    if st.session_state.pending_shipment is not None:

        st.divider()

        st.subheader("Extracted Shipment Information")

        extracted_data = st.session_state.pending_shipment

        st.json(extracted_data)

        # Validate extracted information
        errors = validate_shipment(extracted_data)

        if errors:

            st.warning("Some shipment information needs attention.")

            for error in errors:
                st.error(error)

            st.info(
                "Please correct the extraction or upload a "
                "complete document before approval."
            )

        else:

            st.success("All required shipment fields passed validation.")

            if st.button("Approve Shipment"):

                try:
                    shipment = create_shipment(extracted_data)

                    add_shipment(
                        shipment,
                        st.session_state.orders
                    )

                    st.session_state.pending_shipment = None

                    st.success("Shipment approved and saved successfully!")

                except ValueError as e:
                    st.error(str(e))


elif page=="Order History":

    st.header("Order History")

    if st.session_state.orders:

        st.dataframe(
            st.session_state.orders,
            use_container_width=True
        )

    else:
        st.info("No approved shipments yet.")