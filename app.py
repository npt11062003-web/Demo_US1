import streamlit as st
import pandas as pd
import json
import os
import hashlib
from datetime import datetime
from io import BytesIO


# =========================
# 1. CẤU HÌNH APP
# =========================

st.set_page_config(
    page_title="Tracking Stamp - Optimized Demo",
    page_icon="✅",
    layout="wide"
)

DATA_FILE = "database_demo.json"


# =========================
# 2. HÀM ĐỌC / GHI DATABASE
# =========================

def load_database():
    if not os.path.exists(DATA_FILE):
        return {
            "users": {},
            "surveys": []
        }

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_database(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# =========================
# 3. DỮ LIỆU USE CASE
# =========================

USE_CASE_GROUPS = {
    "A/B/C - Ghi nhận hoạt động": [
        {
            "code": "UC-A01",
            "name": "Đăng ký mã số vùng trồng",
            "support": "Tạo hồ sơ vùng trồng hoặc vùng nguyên liệu"
        },
        {
            "code": "UC-A02",
            "name": "Cấp mã số vùng trồng",
            "support": "Cấp mã định danh FGI cho vùng trồng"
        },
        {
            "code": "UC-A03",
            "name": "Định danh vật lý vùng trồng",
            "support": "Liên kết vùng trồng thực tế với hệ thống"
        },
        {
            "code": "UC-A04",
            "name": "Ghi nhật ký canh tác",
            "support": "Ghi nhận các hoạt động sản xuất tại vùng trồng"
        },
        {
            "code": "UC-A05",
            "name": "Ghi nhận thu hoạch",
            "support": "Ghi nhận thời điểm và sản lượng thu hoạch"
        },
        {
            "code": "UC-A06",
            "name": "Đóng chứa nguyên liệu",
            "support": "Quản lý nguyên liệu sau thu hoạch theo lô chứa"
        },
        {
            "code": "UC-A07",
            "name": "Xuất bán nguyên liệu",
            "support": "Ghi nhận việc bàn giao hoặc bán nguyên liệu"
        },
        {
            "code": "UC-B01",
            "name": "Nhập kho nguyên liệu",
            "support": "Ghi nhận nguyên liệu đầu vào"
        },
        {
            "code": "UC-B02",
            "name": "Lưu kho nguyên liệu",
            "support": "Theo dõi nguyên liệu trong kho"
        },
        {
            "code": "UC-B03",
            "name": "Xuất kho đưa vào chế biến",
            "support": "Ghi nhận nguyên liệu đưa vào sản xuất"
        },
        {
            "code": "UC-B04",
            "name": "Tạo IMW",
            "support": "Tạo mã định danh lô sản xuất"
        },
        {
            "code": "UC-B05",
            "name": "Ghi nhận dữ liệu sản xuất",
            "support": "Ghi nhận các công đoạn chế biến hoặc sản xuất"
        },
        {
            "code": "UC-B06",
            "name": "Nhập kho thành phẩm",
            "support": "Ghi nhận thành phẩm hoàn thành"
        },
        {
            "code": "UC-B07",
            "name": "Xuất bán thành phẩm",
            "support": "Ghi nhận việc bàn giao hoặc bán thành phẩm"
        },
        {
            "code": "UC-C01",
            "name": "Nhập kho sản phẩm",
            "support": "Ghi nhận sản phẩm được tiếp nhận"
        },
        {
            "code": "UC-C02",
            "name": "Lưu kho",
            "support": "Theo dõi sản phẩm trong kho"
        },
        {
            "code": "UC-C03",
            "name": "Xuất bán cho điểm phân phối tiếp theo",
            "support": "Theo dõi luồng di chuyển sản phẩm"
        },
        {
            "code": "UC-C04",
            "name": "Xuất bán đến người tiêu dùng",
            "support": "Ghi nhận sản phẩm đến End User"
        }
    ],

    "RFID - Định danh đối tượng": [
        {
            "code": "UC-R01",
            "name": "Đăng ký sử dụng RFID",
            "support": "Đăng ký nhu cầu sử dụng RFID"
        },
        {
            "code": "UC-R02",
            "name": "Phát hành RFID",
            "support": "Cấp RFID cho đối tượng cần quản lý"
        },
        {
            "code": "UC-R03",
            "name": "Gắn RFID",
            "support": "Gắn RFID lên đối tượng thực tế"
        },
        {
            "code": "UC-R04",
            "name": "Ghi dữ liệu lên RFID",
            "support": "Ghi dữ liệu nhận diện và vận hành"
        },
        {
            "code": "UC-R05",
            "name": "Đọc RFID",
            "support": "Truy xuất dữ liệu từ RFID"
        },
        {
            "code": "UC-R06",
            "name": "Liên kết Parent-Child",
            "support": "Liên kết nhiều cấp đối tượng với nhau"
        },
        {
            "code": "UC-R07",
            "name": "Xóa dữ liệu ghi sai",
            "support": "Hiệu chỉnh dữ liệu RFID khi cần thiết"
        },
        {
            "code": "UC-R08",
            "name": "Hủy RFID đã phát hành",
            "support": "Kết thúc vòng đời RFID"
        }
    ],

    "M - Định danh trách nhiệm": [
        {
            "code": "UC-M01",
            "name": "Đăng ký User",
            "support": "Tạo tài khoản người sử dụng hệ thống"
        },
        {
            "code": "UC-M02",
            "name": "Đăng ký định danh trách nhiệm",
            "support": "Tạo định danh trách nhiệm cho người sử dụng"
        },
        {
            "code": "UC-M03",
            "name": "Phát hành thẻ định danh",
            "support": "Cấp thẻ định danh cho người sử dụng"
        },
        {
            "code": "UC-M04",
            "name": "Kích hoạt thẻ định danh",
            "support": "Kích hoạt quyền sử dụng thẻ định danh"
        },
        {
            "code": "UC-M05",
            "name": "Xác thực thao tác",
            "support": "Xác nhận người thực hiện thao tác"
        },
        {
            "code": "UC-M06",
            "name": "Phê duyệt sự kiện",
            "support": "Xác nhận hoặc phê duyệt các sự kiện quan trọng"
        },
        {
            "code": "UC-M07",
            "name": "Thu hồi thẻ định danh",
            "support": "Hủy hoặc thu hồi quyền sử dụng"
        }
    ],

    "CPM - Kiểm chứng dữ liệu": [
        {
            "code": "UC-P01",
            "name": "Tạo hồ sơ kiểm chứng dữ liệu",
            "support": "Ghi nhận dữ liệu cần kiểm chứng"
        },
        {
            "code": "UC-P02",
            "name": "Xác nhận dữ liệu",
            "support": "Xác nhận dữ liệu bởi người có trách nhiệm"
        },
        {
            "code": "UC-P03",
            "name": "Truy xuất chuỗi trách nhiệm",
            "support": "Xác định ai đã tham gia tạo dữ liệu"
        },
        {
            "code": "UC-P04",
            "name": "Kiểm tra tính toàn vẹn dữ liệu",
            "support": "Kiểm tra dữ liệu có bị thay đổi hay không"
        }
    ],

    "PoA - Bằng chứng bên ngoài hệ thống": [
        {
            "code": "UC-PoA01",
            "name": "Ghi nhận bằng chứng bên ngoài hệ thống",
            "support": "Tiếp nhận và quản lý bằng chứng phát sinh ngoài hệ thống Tracking Stamp"
        }
    ],

    "Trace - Truy xuất nguồn gốc": [
        {
            "code": "UC-T01",
            "name": "Truy ngược nguồn gốc",
            "support": "Xác định sản phẩm được hình thành từ đâu"
        },
        {
            "code": "UC-T02",
            "name": "Theo dõi đường đi sản phẩm",
            "support": "Xác định sản phẩm đã đi qua những đâu"
        },
        {
            "code": "UC-T03",
            "name": "Phân tích phạm vi ảnh hưởng",
            "support": "Xác định đối tượng liên quan khi có sự cố"
        },
        {
            "code": "UC-T04",
            "name": "Xem sơ đồ gia phả sản phẩm",
            "support": "Hiển thị mối quan hệ giữa nguyên liệu, sản phẩm và các lô liên quan"
        }
    ],

    "Intelligence - Phân tích dữ liệu": [
        {
            "code": "UC-I01",
            "name": "Xem lịch sử sự kiện",
            "support": "Theo dõi các sự kiện đã phát sinh"
        },
        {
            "code": "UC-I02",
            "name": "Khám phá nguồn gốc",
            "support": "Xác định nguồn gốc dữ liệu hoặc sản phẩm"
        },
        {
            "code": "UC-I03",
            "name": "Khám phá trách nhiệm",
            "support": "Xác định người hoặc đơn vị liên quan"
        },
        {
            "code": "UC-I07",
            "name": "Khám phá nguyên nhân gốc",
            "support": "Tìm nguyên nhân gây ra sự cố hoặc sai lệch"
        },
        {
            "code": "UC-I14",
            "name": "Khám phá điểm nghẽn",
            "support": "Xác định các điểm gây chậm hoặc cản trở"
        },
        {
            "code": "UC-I17",
            "name": "Khuyến nghị hành động khắc phục",
            "support": "Đề xuất hướng xử lý các vấn đề phát hiện được"
        }
    ],

    "AI - Dự đoán và tối ưu": [
        {
            "code": "UC-AI01",
            "name": "Dự đoán chất lượng",
            "support": "Dự báo chất lượng sản phẩm hoặc nguyên liệu"
        },
        {
            "code": "UC-AI02",
            "name": "Dự đoán sản lượng",
            "support": "Dự báo sản lượng trong tương lai"
        },
        {
            "code": "UC-AI03",
            "name": "Dự đoán rủi ro",
            "support": "Cảnh báo các nguy cơ tiềm ẩn"
        },
        {
            "code": "UC-AI08",
            "name": "Khuyến nghị quy trình",
            "support": "Đề xuất cách vận hành hiệu quả hơn"
        },
        {
            "code": "UC-AI11",
            "name": "Giảm thiểu rủi ro",
            "support": "Đề xuất biện pháp phòng ngừa rủi ro"
        },
        {
            "code": "UC-AI17",
            "name": "Giám sát tự động",
            "support": "Theo dõi hoạt động và cảnh báo bất thường"
        },
        {
            "code": "UC-AI21",
            "name": "Mô phỏng quy trình",
            "support": "Thử nghiệm các phương án vận hành"
        }
    ]
}


# =========================
# 4. CHỌN NHANH THEO LOẠI NHÀ ỨNG DỤNG
# =========================

QUICK_SELECT_RULES = {
    "Vùng trồng / Nguyên liệu": [
        "UC-A01", "UC-A02", "UC-A04", "UC-R02", "UC-M05", "UC-P02", "UC-T01"
    ],
    "Nhà máy chế biến": [
        "UC-B01", "UC-B05", "UC-B06", "UC-R02", "UC-P02", "UC-T01", "UC-T04"
    ],
    "Kho vận / Logistics": [
        "UC-C01", "UC-C02", "UC-C03", "UC-R02", "UC-R05", "UC-T02"
    ],
    "Nhà phân phối / Đại lý": [
        "UC-C02", "UC-C03", "UC-C04", "UC-T02", "UC-T03"
    ],
    "Truy xuất End-to-End": [
        "UC-A01", "UC-A04", "UC-B01", "UC-B05", "UC-C03",
        "UC-R02", "UC-M05", "UC-P02", "UC-T01", "UC-T02", "UC-T04"
    ]
}


# =========================
# 5. KHỞI TẠO SESSION STATE
# =========================

if "current_user" not in st.session_state:
    st.session_state.current_user = None

if "editing_survey_id" not in st.session_state:
    st.session_state.editing_survey_id = None

if "quick_selected_codes" not in st.session_state:
    st.session_state.quick_selected_codes = []

if "selected_priority" not in st.session_state:
    st.session_state.selected_priority = {}


# =========================
# 6. HÀM PHỤ
# =========================

def get_current_user():
    return st.session_state.get("current_user")


def require_login():
    if not get_current_user():
        st.warning("Bạn cần đăng nhập để sử dụng chức năng này.")
        st.stop()


def get_user_surveys(db, email, role):
    if role in ["Sales Technical / AE", "Admin"]:
        return db["surveys"]

    return [
        survey for survey in db["surveys"]
        if survey["user_email"] == email
    ]


# =========================
# 7. TRANG ĐĂNG KÝ
# =========================

def page_register():
    st.title("Đăng ký tài khoản")

    db = load_database()

    with st.form("register_form"):
        company_name = st.text_input("Tên đơn vị")
        contact_name = st.text_input("Người phụ trách")
        email = st.text_input("Email")
        password = st.text_input("Mật khẩu", type="password")

        role = st.selectbox(
            "Vai trò",
            ["Nhà ứng dụng", "Sales Technical / AE", "Admin"]
        )

        submitted = st.form_submit_button("Đăng ký")

    if submitted:
        email = email.strip().lower()

        if not company_name or not contact_name or not email or not password:
            st.error("Vui lòng nhập đầy đủ thông tin.")
            return

        if email in db["users"]:
            st.error("Email này đã được đăng ký.")
            return

        db["users"][email] = {
            "password": hash_password(password),
            "role": role,
            "profile": {
                "company_name": company_name,
                "contact_name": contact_name,
                "email": email,
                "position": "",
                "phone": "",
                "address": "",
                "business_fields": [],
                "application_type": "",
                "main_product": "",
                "current_operation": "",
                "current_problems": [],
                "goals": "",
                "sales_name": "",
                "sales_code": "",
                "sales_phone": "",
                "sales_email": ""
            }
        }

        save_database(db)
        st.success("Đăng ký thành công. Bạn có thể đăng nhập.")


# =========================
# 8. TRANG ĐĂNG NHẬP
# =========================

def page_login():
    st.title("Đăng nhập")

    db = load_database()

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Mật khẩu", type="password")
        submitted = st.form_submit_button("Đăng nhập")

    if submitted:
        email = email.strip().lower()

        if email not in db["users"]:
            st.error("Email chưa được đăng ký.")
            return

        user = db["users"][email]

        if user["password"] != hash_password(password):
            st.error("Mật khẩu không đúng.")
            return

        st.session_state.current_user = email
        st.success("Đăng nhập thành công.")
        st.rerun()


# =========================
# 9. TRANG TỔNG QUAN
# =========================

def page_dashboard():
    require_login()

    db = load_database()
    email = get_current_user()
    user = db["users"][email]
    profile = user["profile"]
    role = user["role"]

    user_surveys = get_user_surveys(db, email, role)

    st.title("Tổng quan hồ sơ khảo sát")

    st.info(f"Xin chào: {profile.get('contact_name', email)} | Vai trò: {role}")

    total_surveys = len(user_surveys)
    total_selected = sum(len(s.get("items", [])) for s in user_surveys)
    submitted_surveys = len([s for s in user_surveys if s.get("status") != "Bản nháp"])

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Số bản khảo sát", total_surveys)

    with col2:
        st.metric("Tổng nhu cầu đã chọn", total_selected)

    with col3:
        st.metric("Hồ sơ đã gửi / xử lý", submitted_surveys)

    st.divider()

    st.subheader("Hành trình triển khai")
    st.write(
        """
        User Story Level 1 → Lựa chọn nhu cầu → User Story Level 2 → Khảo sát hiện thực 
        → User Story Level 3 → Thiết kế Use Case → Thiết kế giải pháp → Triển khai Tracking Stamp
        """
    )


# =========================
# 10. TRANG THÔNG TIN NHÀ ỨNG DỤNG
# =========================

def page_profile():
    require_login()

    db = load_database()
    email = get_current_user()
    profile = db["users"][email]["profile"]

    st.title("Thông tin Nhà ứng dụng")

    business_field_options = [
        "Nông nghiệp",
        "Thủy sản",
        "Thực phẩm",
        "Dược phẩm",
        "Mỹ phẩm",
        "Logistics",
        "Công nghiệp",
        "Khác"
    ]

    application_type_options = [
        "Vùng trồng / Nguyên liệu",
        "Nhà máy chế biến",
        "Kho vận / Logistics",
        "Nhà phân phối / Đại lý",
        "Truy xuất End-to-End",
        "Khác"
    ]

    problem_options = [
        "Không kiểm soát được nguồn gốc",
        "Không biết ai chịu trách nhiệm",
        "Dữ liệu phân tán",
        "Khó truy xuất",
        "Khó kiểm tra gian lận",
        "Thiếu dữ liệu cho AI",
        "Khác"
    ]

    current_application_type = profile.get("application_type", "")
    if current_application_type not in application_type_options:
        current_application_type = application_type_options[0]

    with st.form("profile_form"):
        st.subheader("1. Thông tin cơ bản")

        company_name = st.text_input("Tên đơn vị", value=profile.get("company_name", ""))
        contact_name = st.text_input("Người phụ trách", value=profile.get("contact_name", ""))
        position = st.text_input("Chức vụ", value=profile.get("position", ""))
        phone = st.text_input("Điện thoại", value=profile.get("phone", ""))
        user_email = st.text_input("Email", value=profile.get("email", email))
        address = st.text_input("Địa chỉ", value=profile.get("address", ""))

        st.subheader("2. Lĩnh vực và loại Nhà ứng dụng")

        business_fields = st.multiselect(
            "Lĩnh vực hoạt động",
            business_field_options,
            default=profile.get("business_fields", [])
        )

        application_type = st.selectbox(
            "Đơn vị hiện đang tham gia giai đoạn nào?",
            application_type_options,
            index=application_type_options.index(current_application_type)
        )

        st.subheader("3. Sản phẩm và vận hành")

        main_product = st.text_area(
            "Sản phẩm chính",
            value=profile.get("main_product", "")
        )

        current_operation = st.text_area(
            "Mô tả hoạt động hiện tại",
            value=profile.get("current_operation", ""),
            height=120
        )

        current_problems = st.multiselect(
            "Vấn đề đang gặp",
            problem_options,
            default=profile.get("current_problems", [])
        )

        goals = st.text_area(
            "Mục tiêu mong muốn",
            value=profile.get("goals", "")
        )

        st.subheader("4. Đại diện thương mại hỗ trợ")

        sales_name = st.text_input("Họ tên AE", value=profile.get("sales_name", ""))
        sales_code = st.text_input("Mã số chuyên viên", value=profile.get("sales_code", ""))
        sales_phone = st.text_input("Số điện thoại AE", value=profile.get("sales_phone", ""))
        sales_email = st.text_input("Email AE", value=profile.get("sales_email", ""))

        submitted = st.form_submit_button("Lưu thông tin")

    if submitted:
        missing = []

        if not company_name:
            missing.append("Tên đơn vị")

        if not contact_name:
            missing.append("Người phụ trách")

        if not phone:
            missing.append("Điện thoại")

        if not main_product:
            missing.append("Sản phẩm chính")

        if missing:
            st.error("Vui lòng bổ sung: " + ", ".join(missing))
            return

        db["users"][email]["profile"] = {
            "company_name": company_name,
            "contact_name": contact_name,
            "email": user_email,
            "position": position,
            "phone": phone,
            "address": address,
            "business_fields": business_fields,
            "application_type": application_type,
            "main_product": main_product,
            "current_operation": current_operation,
            "current_problems": current_problems,
            "goals": goals,
            "sales_name": sales_name,
            "sales_code": sales_code,
            "sales_phone": sales_phone,
            "sales_email": sales_email
        }

        save_database(db)
        st.success("Đã lưu thông tin Nhà ứng dụng.")


# =========================
# 11. CHỌN NHANH USE CASE
# =========================

def apply_quick_select(application_type):
    codes = QUICK_SELECT_RULES.get(application_type, [])
    st.session_state.quick_selected_codes = codes

    for code in codes:
        st.session_state.selected_priority[code] = "H"

    st.success(f"Đã gợi ý {len(codes)} nhu cầu cho nhóm: {application_type}")


# =========================
# 12. TRANG KHẢO SÁT NHU CẦU
# =========================

def page_survey():
    require_login()

    db = load_database()
    email = get_current_user()
    profile = db["users"][email]["profile"]

    st.title("Khảo sát nhu cầu triển khai")

    st.info(
        """
        Vui lòng chọn các nhu cầu đang quan tâm và chọn mức độ ưu tiên:
        L = Low, M = Medium, H = High, C = Critical.
        """
    )

    st.subheader("Chọn nhanh theo loại Nhà ứng dụng")

    application_type = profile.get("application_type", "Vùng trồng / Nguyên liệu")

    quick_options = list(QUICK_SELECT_RULES.keys())
    quick_index = quick_options.index(application_type) if application_type in quick_options else 0

    quick_type = st.selectbox(
        "Chọn nhóm gợi ý",
        quick_options,
        index=quick_index
    )

    if st.button("Áp dụng chọn nhanh"):
        apply_quick_select(quick_type)
        st.rerun()

    st.divider()

    editing_survey = None

    if st.session_state.editing_survey_id:
        for survey in db["surveys"]:
            if survey["id"] == st.session_state.editing_survey_id:
                editing_survey = survey
                break

    old_items = {}

    if editing_survey:
        for item in editing_survey["items"]:
            old_items[item["code"]] = item

        st.warning(f"Đang cập nhật khảo sát: {editing_survey['id']}")

    selected_items = []

    tabs = st.tabs(list(USE_CASE_GROUPS.keys()))

    with st.form("survey_form"):
        for tab, group_name in zip(tabs, USE_CASE_GROUPS.keys()):
            with tab:
                st.subheader(group_name)

                for item in USE_CASE_GROUPS[group_name]:
                    code = item["code"]

                    old_selected = code in old_items
                    quick_selected = code in st.session_state.quick_selected_codes

                    default_selected = old_selected or quick_selected

                    if old_selected:
                        default_priority = old_items[code]["priority"]
                    elif code in st.session_state.selected_priority:
                        default_priority = st.session_state.selected_priority[code]
                    else:
                        default_priority = "M"

                    col1, col2, col3, col4 = st.columns([1, 2, 5, 2])

                    with col1:
                        selected = st.checkbox(
                            "Chọn",
                            value=default_selected,
                            key=f"select_{code}"
                        )

                    with col2:
                        st.write(f"**{code}**")

                    with col3:
                        st.write(f"**{item['name']}**")
                        st.caption(item["support"])

                    with col4:
                        priority = st.radio(
                            "Priority",
                            ["L", "M", "H", "C"],
                            index=["L", "M", "H", "C"].index(default_priority),
                            horizontal=True,
                            key=f"priority_{code}"
                        )

                    if selected:
                        selected_items.append({
                            "code": code,
                            "name": item["name"],
                            "support": item["support"],
                            "priority": priority,
                            "group": group_name
                        })

                    st.divider()

        status = st.selectbox(
            "Trạng thái hồ sơ",
            [
                "Bản nháp",
                "Đã gửi",
                "Đang phân tích",
                "Cần bổ sung thông tin",
                "Đã chuyển User Story Level 2"
            ]
        )

        note = st.text_area("Ghi chú thêm của Nhà ứng dụng / AE")

        submitted = st.form_submit_button("Lưu khảo sát")

    if submitted:
        if len(selected_items) == 0:
            st.error("Bạn chưa chọn nhu cầu nào.")
            return

        critical_count = len([i for i in selected_items if i["priority"] == "C"])

        if critical_count > 8:
            st.warning("Bạn đang chọn nhiều nhu cầu Critical. Nên kiểm tra lại phạm vi ưu tiên.")

        now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        if editing_survey:
            for survey in db["surveys"]:
                if survey["id"] == editing_survey["id"]:
                    survey["updated_at"] = now
                    survey["items"] = selected_items
                    survey["status"] = status
                    survey["note"] = note
                    break

            save_database(db)
            st.session_state.editing_survey_id = None
            st.success("Đã cập nhật khảo sát.")
            st.rerun()

        else:
            new_survey = {
                "id": str(int(datetime.now().timestamp())),
                "user_email": email,
                "created_at": now,
                "updated_at": now,
                "status": status,
                "note": note,
                "items": selected_items
            }

            db["surveys"].append(new_survey)
            save_database(db)

            st.session_state.quick_selected_codes = []
            st.session_state.selected_priority = {}

            st.success("Đã lưu khảo sát mới.")


# =========================
# 13. TRANG LỊCH SỬ KHẢO SÁT
# =========================

def page_history():
    require_login()

    db = load_database()
    email = get_current_user()
    user = db["users"][email]
    role = user["role"]

    st.title("Lịch sử khảo sát")

    surveys = get_user_surveys(db, email, role)

    if not surveys:
        st.info("Chưa có khảo sát nào.")
        return

    for survey in surveys:
        with st.container(border=True):
            st.write(f"**Mã khảo sát:** {survey['id']}")
            st.write(f"**Người tạo:** {survey['user_email']}")
            st.write(f"**Ngày tạo:** {survey['created_at']}")
            st.write(f"**Ngày cập nhật:** {survey['updated_at']}")
            st.write(f"**Trạng thái:** {survey['status']}")
            st.write(f"**Số nhu cầu đã chọn:** {len(survey['items'])}")

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Mở để cập nhật", key=f"edit_{survey['id']}"):
                    st.session_state.editing_survey_id = survey["id"]
                    st.success("Đã mở khảo sát. Vào mục 'Khảo sát nhu cầu' để cập nhật.")
                    st.rerun()

            with col2:
                if st.button("Xem chi tiết", key=f"view_{survey['id']}"):
                    df = pd.DataFrame(survey["items"])
                    st.dataframe(df, use_container_width=True)


# =========================
# 14. BÁO CÁO TỔNG HỢP
# =========================

def generate_recommendation(items):
    critical = [i for i in items if i["priority"] == "C"]
    high = [i for i in items if i["priority"] == "H"]

    priority_items = critical + high
    priority_codes = [i["code"] for i in priority_items]

    if not priority_items:
        return "Chưa có nhu cầu ưu tiên cao. Đề xuất Nhà ứng dụng rà soát lại các vấn đề thực tế trước khi chuyển sang User Story Level 2."

    groups = list(set([i["group"] for i in priority_items]))

    recommendation = "Nhà ứng dụng có nhu cầu ưu tiên cao ở các nhóm: "
    recommendation += ", ".join(groups) + ". "
    recommendation += "Đề xuất bước tiếp theo: xây dựng User Story Level 2 cho các mã UC ưu tiên: "
    recommendation += ", ".join(priority_codes)

    return recommendation


def page_summary():
    require_login()

    db = load_database()
    email = get_current_user()
    user = db["users"][email]
    role = user["role"]

    st.title("Báo cáo tổng hợp User Story Level 1")

    surveys = get_user_surveys(db, email, role)

    if not surveys:
        st.info("Chưa có dữ liệu khảo sát.")
        return

    survey_options = {
        f"{s['id']} - {s['user_email']} - {s['created_at']}": s
        for s in surveys
    }

    selected_label = st.selectbox(
        "Chọn bản khảo sát để xem báo cáo",
        list(survey_options.keys())
    )

    survey = survey_options[selected_label]
    items = survey["items"]

    db_user = db["users"].get(survey["user_email"], {})
    profile = db_user.get("profile", {})

    st.subheader("1. Thông tin Nhà ứng dụng")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**Tên đơn vị:** {profile.get('company_name', '')}")
        st.write(f"**Người phụ trách:** {profile.get('contact_name', '')}")
        st.write(f"**Điện thoại:** {profile.get('phone', '')}")

    with col2:
        st.write(f"**Email:** {profile.get('email', '')}")
        st.write(f"**Loại Nhà ứng dụng:** {profile.get('application_type', '')}")
        st.write(f"**Sản phẩm chính:** {profile.get('main_product', '')}")

    st.divider()

    st.subheader("2. Chỉ số tổng hợp")

    total = len(items)
    critical_count = len([i for i in items if i["priority"] == "C"])
    high_count = len([i for i in items if i["priority"] == "H"])

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Tổng nhu cầu", total)

    with col2:
        st.metric("Critical", critical_count)

    with col3:
        st.metric("High", high_count)

    with col4:
        st.metric("Trạng thái", survey["status"])

    st.divider()

    st.subheader("3. Danh sách nhu cầu đã chọn")

    df = pd.DataFrame(items)
    st.dataframe(df, use_container_width=True)

    st.subheader("4. Thống kê Priority")

    priority_count = df["priority"].value_counts().reset_index()
    priority_count.columns = ["Priority", "Số lượng"]

    st.bar_chart(priority_count.set_index("Priority"))

    st.divider()

    st.subheader("5. Nhận định sơ bộ của Tracking Stamp")

    recommendation = generate_recommendation(items)
    st.success(recommendation)

    st.subheader("6. Bước tiếp theo đề xuất")

    st.write(
        """
        1. Kiểm tra lại các nhu cầu Critical và High.
        2. Làm rõ bài toán thực tế với Nhà ứng dụng.
        3. Xây dựng User Story Level 2 cho các UC ưu tiên.
        4. Chuẩn bị khảo sát thực tế để xây dựng User Story Level 3.
        5. Sau User Story Level 3 mới thiết kế Use Case và giải pháp triển khai.
        """
    )


# =========================
# 15. XUẤT FILE EXCEL / JSON
# =========================

def create_excel_report(profile, survey):
    output = BytesIO()

    profile_df = pd.DataFrame([profile])
    items_df = pd.DataFrame(survey["items"])

    if not items_df.empty:
        priority_df = items_df["priority"].value_counts().reset_index()
        priority_df.columns = ["Priority", "Số lượng"]
    else:
        priority_df = pd.DataFrame(columns=["Priority", "Số lượng"])

    next_step_df = pd.DataFrame([
        {"Bước": 1, "Nội dung": "Rà soát nhu cầu Critical và High"},
        {"Bước": 2, "Nội dung": "Xây dựng User Story Level 2"},
        {"Bước": 3, "Nội dung": "Khảo sát thực tế để xây dựng User Story Level 3"},
        {"Bước": 4, "Nội dung": "Thiết kế Use Case và giải pháp Tracking Stamp"}
    ])

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        profile_df.to_excel(writer, index=False, sheet_name="Thong tin AE")
        items_df.to_excel(writer, index=False, sheet_name="UC da chon")
        priority_df.to_excel(writer, index=False, sheet_name="Thong ke Priority")
        next_step_df.to_excel(writer, index=False, sheet_name="Buoc tiep theo")

    output.seek(0)
    return output


def page_export():
    require_login()

    db = load_database()
    email = get_current_user()
    user = db["users"][email]
    role = user["role"]

    st.title("Xuất dữ liệu")

    surveys = get_user_surveys(db, email, role)

    if not surveys:
        st.info("Chưa có dữ liệu để xuất.")
        return

    survey_options = {
        f"{s['id']} - {s['user_email']} - {s['created_at']}": s
        for s in surveys
    }

    selected_label = st.selectbox(
        "Chọn khảo sát cần xuất",
        list(survey_options.keys())
    )

    survey = survey_options[selected_label]
    profile = db["users"][survey["user_email"]]["profile"]

    json_data = json.dumps(
        {
            "profile": profile,
            "survey": survey
        },
        ensure_ascii=False,
        indent=4
    )

    st.download_button(
        label="Tải JSON",
        data=json_data,
        file_name="tracking_stamp_user_story_level1.json",
        mime="application/json"
    )

    excel_file = create_excel_report(profile, survey)

    st.download_button(
        label="Tải Excel báo cáo",
        data=excel_file,
        file_name="tracking_stamp_user_story_level1_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# =========================
# 16. TRANG ADMIN / AE
# =========================

def page_admin():
    require_login()

    db = load_database()
    email = get_current_user()
    user = db["users"][email]

    if user["role"] not in ["Sales Technical / AE", "Admin"]:
        st.warning("Bạn không có quyền truy cập trang này.")
        st.stop()

    st.title("Quản trị khảo sát AE/Admin")

    if not db["surveys"]:
        st.info("Chưa có khảo sát nào.")
        return

    for survey in db["surveys"]:
        with st.container(border=True):
            st.write(f"**Mã khảo sát:** {survey['id']}")
            st.write(f"**Người tạo:** {survey['user_email']}")
            st.write(f"**Trạng thái hiện tại:** {survey['status']}")
            st.write(f"**Số nhu cầu:** {len(survey['items'])}")

            status_options = [
                "Bản nháp",
                "Đã gửi",
                "Đang phân tích",
                "Cần bổ sung thông tin",
                "Đã chuyển User Story Level 2",
                "Đã khảo sát thực tế",
                "Đã đóng"
            ]

            current_status = survey.get("status", "Bản nháp")
            if current_status not in status_options:
                current_status = "Bản nháp"

            new_status = st.selectbox(
                "Cập nhật trạng thái",
                status_options,
                index=status_options.index(current_status),
                key=f"status_{survey['id']}"
            )

            ae_note = st.text_area(
                "Ghi chú AE/Admin",
                value=survey.get("ae_note", ""),
                key=f"note_{survey['id']}"
            )

            if st.button("Lưu cập nhật", key=f"save_status_{survey['id']}"):
                survey["status"] = new_status
                survey["ae_note"] = ae_note
                survey["updated_at"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

                save_database(db)
                st.success("Đã cập nhật trạng thái khảo sát.")
                st.rerun()


# =========================
# 17. ĐĂNG XUẤT
# =========================

def logout():
    st.session_state.current_user = None
    st.session_state.editing_survey_id = None
    st.session_state.quick_selected_codes = []
    st.session_state.selected_priority = {}
    st.success("Đã đăng xuất.")
    st.rerun()


# =========================
# 18. MENU CHÍNH
# =========================

def main():
    st.sidebar.title("Tracking Stamp Demo")

    if get_current_user():
        db = load_database()
        email = get_current_user()
        user = db["users"][email]
        role = user["role"]

        st.sidebar.success(f"Đang đăng nhập: {email}")
        st.sidebar.info(f"Vai trò: {role}")

        menu_items = [
            "Tổng quan",
            "Thông tin Nhà ứng dụng",
            "Khảo sát nhu cầu",
            "Lịch sử khảo sát",
            "Báo cáo tổng hợp",
            "Xuất dữ liệu"
        ]

        if role in ["Sales Technical / AE", "Admin"]:
            menu_items.append("Quản trị AE/Admin")

        menu_items.append("Đăng xuất")

        menu = st.sidebar.radio("Chọn chức năng", menu_items)

        if menu == "Tổng quan":
            page_dashboard()

        elif menu == "Thông tin Nhà ứng dụng":
            page_profile()

        elif menu == "Khảo sát nhu cầu":
            page_survey()

        elif menu == "Lịch sử khảo sát":
            page_history()

        elif menu == "Báo cáo tổng hợp":
            page_summary()

        elif menu == "Xuất dữ liệu":
            page_export()

        elif menu == "Quản trị AE/Admin":
            page_admin()

        elif menu == "Đăng xuất":
            logout()

    else:
        menu = st.sidebar.radio(
            "Chọn chức năng",
            ["Đăng nhập", "Đăng ký"]
        )

        if menu == "Đăng nhập":
            page_login()

        elif menu == "Đăng ký":
            page_register()


main()