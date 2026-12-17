# Báo cáo học kiến thức Tarot

Ngày: 17/12/2026

## 1. Kết quả chính

| Hạng mục | Kết quả |
|---|---|
| Số lá đã học | **78 / 78** (22 Ẩn Chính, 14 Gậy, 14 Cốc, 14 Kiếm, 14 Tiền) |
| Số nghĩa (78 lá × xuôi/ngược) | **156 / 156** |
| Lá còn thiếu nghĩa xuôi / ngược | **0 / 0** |
| Mục bị trống trong 10 mục mỗi chiều | **0** (đã kiểm tra tự động khi tạo file) |

Mỗi lá, mỗi chiều (xuôi và ngược) có đủ 10 mục: `tu_khoa`, `y_nghia`, `tinh_yeu`, `gia_dinh`, `cong_viec`, `hoc_tap`, `tai_chinh`, `suc_khoe`, `cam_xuc`, `loi_khuyen`.
Ngoài ra mỗi lá còn có: `id`, `ten_tieng_anh`, `ten_tieng_viet`, `nhom_bai`, `nguyen_to`, `so_thu_tu`, `con_so_va_bieu_tuong`, `co_khong`, `ket_hop_voi_la_khac`, `nguon_tham_khao`, `ghi_chu_du_lieu`.

## 2. Trang nào đọc được, trang nào lỗi

Mọi trang được tải bằng `curl`, giãn cách 3 giây giữa các lần tải. Trước khi tải hàng loạt, tôi đã đọc robots.txt của từng trang.

### Danh sách 1 (yêu cầu đầu tiên)

| Trang | Trạng thái | Ghi chú |
|---|---|---|
| https://mystichouse.vn/ | ✅ đọc được (200) | Trang chủ chủ yếu liên kết tới danh mục bán bộ bài; chưa tìm thấy trang ý nghĩa từng lá nên chưa dùng (robots.txt yêu cầu giãn cách 10 giây). |
| https://tarot.vn/ | ✅ trang chủ đọc được (200) | Trang "Giải ý nghĩa 78 lá" và bài về năng lượng lá Hoàng Gia bị **lỗi giao thức HTTP/2 (PROTOCOL_ERROR)**, không tải được. |
| https://labaitarot.com/ | ❌ lỗi | **CONNECT tunnel failed, 502**: máy chủ không phản hồi. |
| https://labyrinthos.co/blogs/tarot-card-meanings-list | ✅ đọc được (200) | Đã tải đủ **78 trang lá**: dùng cho tình yêu, sự nghiệp, tài chính và mục cảm xúc ("as feelings"). |
| https://www.biddytarot.com/tarot-card-meanings/ | ✅ đọc được (200) | Chuyển hướng sang biddytarot.com. Trang lá chỉ có nghĩa chung, nên chỉ dùng để tham khảo. |
| https://www.learntarot.com/course.htm | ✅ đọc được (200) | Đọc được nhưng chưa dùng làm nguồn cho các lá. |
| https://www.thetarotguide.com/ | ❌ lỗi | **HTTP 403 Forbidden**: trang chặn truy cập tự động. |

### Danh sách 2 (file tài liệu bạn gửi)

| Trang | Trạng thái | Đã dùng cho |
|---|---|---|
| Thiên Tuệ (thientue.vn) | ✅ 200, **tải đủ 78 lá** (`?la=1` → `?la=78`) | **Nguồn gốc chính**: từ khóa, nghĩa xuôi/ngược, tình yêu, công việc, tiền bạc, nguyên tố |
| Sao Ơi (fomumu.com/tarot/y-nghia/) | ✅ 200 | Đối chiếu 78 lá xuôi/ngược: **khớp** với bản đã viết |
| Hiểu Bản Thân (hieuban.com/tarot/la-bai) | ✅ 200 | Đối chiếu từ khóa (robots.txt cho phép Claude-User, chặn bot thu thập; chỉ đọc 1 trang danh sách) |
| FPT Shop | ❌ **HTTP 403** | Trang chặn truy cập tự động |
| Tarot Knows Everything (?lang=vi) | ✅ 200 | Đối chiếu từ khóa; bản tiếng Việt là máy dịch, nhiều chỗ sai nên chỉ tham khảo |
| Judgement Tarot (?lang=vi) | ✅ 200 | Trang danh sách đọc được; trang chi tiết lá chỉ có tiếng Anh và hiển thị bằng JavaScript nên không đọc được nội dung |
| Mindpickers (mẫu 9 Tiền) | ✅ 200 | Mục sức khỏe của lá **Chín Tiền**. robots.txt chặn bot AI (ClaudeBot, Claude-Web) và chỉ cho phép dùng để tham khảo, nên **chỉ đọc đúng 1 trang bạn đưa**, không tải hàng loạt |
| Điện Máy Xanh (Page of Wands) | ❌ lỗi | **Connection reset by peer**: máy chủ ngắt kết nối |
| ZaloPay Tarot | ✅ 200 | Nguyên tắc cho mục sức khỏe: Tarot không thay thế bác sĩ |
| myarcana.me (Celtic tiếng Việt) | ✅ 200 | 10 vị trí của trải bài Chữ thập Celtic |
| tarothuyenbi.info (Celtic) | ✅ 200 | Đối chiếu |
| shinkofa.com (3 lá + Celtic) | ✅ 200 | Các biến thể trải 3 lá |
| llewellyn.com (Celtic) | ✅ 200 | Đối chiếu |
| Thầy Ứng Khiêm (Có/Không 78 lá) | ✅ 200 | **Bảng Có/Không đủ 78 lá**, quy tắc 3 lá, top 10 cặp lá |
| mysticanswer.com | ✅ 200 | Tham khảo Có/Không + thời gian |
| Biddy Tarot – timing | ✅ 200 | Thời gian theo bộ (Gậy = ngày/xuân, Kiếm = tuần/thu, Cốc = tháng/hè, Tiền = năm/đông), bộ ↔ cung hoàng đạo |
| lunary.app | ✅ 200 | Tham khảo Có/Không |
| themystica.com (kết hợp lá) | ✅ 200 | ~37 cặp lá phổ biến (nghĩa tình yêu, công việc, Có/Không) |
| tarotcard.top (chiêm tinh) | ❌ lỗi | **Chứng chỉ SSL đã hết hạn**: trình tải từ chối kết nối, không đọc được |
| vialunis.com | ✅ 200 | Tham khảo kỹ thuật đọc nâng cao |

## 3. Phần nào lấy từ nguồn, phần nào là suy luận (nói rõ, không bịa)

- **Lấy từ nguồn, viết lại bằng lời của tôi** (không chép nguyên văn): `tu_khoa`, `y_nghia`, `tinh_yeu`, `cong_viec`, `tai_chinh` (Thiên Tuệ + Labyrinthos), `cam_xuc` (Labyrinthos), `co_khong` (Thầy Ứng Khiêm), `ket_hop_voi_la_khac` (Thầy Ứng Khiêm + themystica).
- **Suy luận từ nghĩa gốc của lá**: `gia_dinh`, `hoc_tap`, `suc_khoe`, `loi_khuyen`. Không trang nào đọc được có sẵn các mục này cho đủ 78 lá. Trang có (Mindpickers) cấm tải hàng loạt, trang còn lại (Điện Máy Xanh) bị lỗi. Theo yêu cầu "không để trống Gia đình và Sức khỏe", tôi viết các mục này dựa trên từ khóa và nghĩa xuôi/ngược đã có nguồn. Mỗi lá đều có ghi chú việc này trong trường `ghi_chu_du_lieu`. Riêng lá **Chín Tiền**, mục sức khỏe dựa trên Mindpickers.
- **Mục sức khỏe** chỉ nói về năng lượng, thói quen, tinh thần; **không chẩn đoán bệnh**.
- Kiến thức phổ biến **chưa đối chiếu được** với nguồn trong danh sách (đã đánh dấu trong `kien-thuc-bo-tro.json`):
  - bảng cung hoàng đạo ↔ lá Ẩn Chính (do tarotcard.top lỗi SSL);
  - cách tính lá chủ mệnh;
  - quy ước năng lượng âm/dương của lá Hoàng Gia (do bài trên tarot.vn lỗi tải);
  - quy tắc tương tác nguyên tố.

## 4. Lá nào còn thiếu, thiếu mục nào

- **Không lá nào thiếu nghĩa xuôi hoặc ngược (0/0).**
- `ket_hop_voi_la_khac`: chỉ những lá nằm trong ~47 cặp phổ biến mới có dữ liệu. Các lá khác để mảng rỗng `[]`. Trang themystica có 3.003 cặp, nhưng nội dung từng cặp hiển thị bằng công cụ JavaScript nên không đọc được.
- Các mục của yêu cầu đầu tiên `diem_manh`, `diem_han_che`, `bai_hoc`, `moi_quan_he`: **CHƯA CÓ DỮ LIỆU** riêng. Danh sách yêu cầu mới thay bằng các mục tình cảm, công việc, gia đình, sức khỏe. Ý của "mối quan hệ" nằm trong `tinh_yeu`, `gia_dinh`, `cam_xuc`; ý của "bài học" nằm trong `loi_khuyen`.

## 5. Danh sách file đã tạo (tất cả là file MỚI trong `data/tarot/`)

| File | Nội dung |
|---|---|
| `major-arcana.json` | 22 lá Ẩn Chính |
| `wands.json` | 14 lá Gậy |
| `cups.json` | 14 lá Cốc |
| `swords.json` | 14 lá Kiếm |
| `pentacles.json` | 14 lá Tiền |
| `kien-thuc-bo-tro.json` | Thời gian, nguyên tố, chiêm tinh, Có/Không, trải bài 3 lá và Celtic, lá chủ mệnh, lá Hoàng Gia, nguyên tắc sức khỏe |
| `kho-tarot.js` | Bản gọn của 5 file JSON để web nạp được, kể cả khi mở trực tiếp từ file. Tự sinh, không sửa tay |
| `tao-kho-js.py` | Script sinh `kho-tarot.js`: `python3 data/tarot/tao-kho-js.py` |
| `BAO-CAO.md` | Báo cáo này |

## 6. Thay đổi trên web (`index.html`) – theo yêu cầu thứ hai của bạn

Trong yêu cầu đầu tiên bạn dặn không sửa code. Ở tin nhắn sau, bạn yêu cầu thêm 3 mục vào web và để Tarot dựa vào đó giải bài, nên `index.html` đã được sửa như sau:

- Thêm **ngày / tháng / năm sinh** (3 ô chọn), **giới tính** (Nam / Nữ), **vấn đề muốn hỏi**: 6 ô Tình duyên, Gia đình, Công việc, Học tập, Tài chính, Sức khoẻ (bạn ghi "5 ô" nhưng liệt kê 6 mục, nên làm đủ 6), và **tâm sự về hoàn cảnh của bạn**: ô viết tự do, gợi ý mẫu thay đổi theo vấn đề đã chọn. Nút Trải Bài chỉ mở khi đã điền đủ.
- Lời giải từng lá hiện **đúng mục theo chủ đề** lấy từ kho (gia đình, học tập, sức khỏe…), kèm lời khuyên. Riêng chủ đề tình duyên có thêm "về phía người ấy".
- Lời kết dùng:
  - **hoàn cảnh** người hỏi tâm sự (trang tìm từ khoá như "đổi việc", "chia tay", "thi", "nợ", "mất ngủ"… để thêm lời khuyên sát hoàn cảnh, mức độ theo độ thuận/nghịch của trải bài);
  - mức **Có/Không** của từng lá để đánh giá thuận hay nghịch;
  - **cung hoàng đạo** và **lá chủ mệnh** tính từ ngày sinh;
  - **giới tính**, để đọc lá Hoàng Gia (lá này nói về bạn hay về người ấy);
  - **cặp lá kết hợp**;
  - **gợi ý thời gian** theo bộ của lá Tương Lai.
