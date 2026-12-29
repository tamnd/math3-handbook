---
title: "Ghi chú"
source: content/C17-convex-analysis/01-separation/notes.md
source_hash: "24c1b138"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1933, Mazur chứng minh rằng một đa tạp tuyến tính đóng không chứa điểm trong nào của một vật thể lồi thì nằm trong một siêu phẳng sao cho vật thể lồi ở về một phía của siêu phẳng đó [@mazur1933]. Chứng minh của ông dùng phiếm hàm Minkowski. Ông cũng chỉ ra rằng một tập lồi đóng thì đóng yếu, dưới dạng sau: một giới hạn yếu của một dãy là một giới hạn theo chuẩn của các tổ hợp lồi của các số hạng của nó. @cor:csep-mazur chứa kết quả này. Năm 1940, Krein và Šmulian nghiên cứu các tập lồi chính quy trong đối ngẫu của một không gian Banach [@kreinsmulian1940]. Một tập là lồi chính quy khi một phần tử của không gian tách nó khỏi mỗi điểm nằm ngoài. Họ chứng minh rằng một tập là lồi chính quy khi giao của nó với mỗi tập lồi chính quy bị chặn là lồi chính quy, và đây là @thm:csep-krein-smulian.

Năm 1961, Bishop và Phelps công bố một bài ngắn hai trang với nhan đề "A proof that every Banach space is subreflexive" [@bishopphelps1961]. Một không gian là dưới phản xạ khi các phiếm hàm đạt được chuẩn của chúng trù mật trong đối ngẫu, và phần 2 của @thm:csep-bishop-phelps cho điều này với mọi tập lồi đóng bị chặn. Năm 1964, James chứng minh rằng một không gian Banach là phản xạ khi mỗi phiếm hàm tuyến tính liên tục đạt được supremum của nó trên mặt cầu đơn vị [@james1964]. Năm 1966, Dieudonné công bố một bài ngắn ba trang về sự tách các tập lồi [@dieudonne1966], và tiêu chuẩn đóng @thm:csep-dieudonne mang tên ông. Năm 1992, Borwein và Lewis viết về phần trong tựa tương đối và lý thuyết đối ngẫu cho các quy hoạch lồi hữu hạn một phần [@borweinlewis1992].

## Đi tiếp từ đây

Chương 2 dùng các cặp đối ngẫu và các hàm tựa cho các hàm liên hợp. Chương đó chứng minh định lý Fenchel-Moreau bằng cách tách một điểm khỏi một trên đồ thị, như trong chứng minh của @thm:csep-bipolar. Chương đó dùng @thm:csep-core cho tính liên tục của các hàm lồi trên một không gian Banach. Chương 8 và Chương 9 trình bày các quy hoạch nón. Ở đó, một ảnh không đóng của một nón, như trong @ex:csep-image-not-closed, dẫn tới một khe giữa giá trị của một quy hoạch và giá trị của đối ngẫu của nó.

## Sách khác

Zălinescu trình bày giải tích lồi trong các không gian vectơ tổng quát, với phần trong đại số, các tổng và ảnh đóng, và các điều kiện chính quy của ràng buộc [@zalinescu2002]. Barbu và Precupanu trình bày tính lồi trong các không gian Banach với các ứng dụng vào tối ưu hóa [@barbuprecupanu2012]. Tập bài giảng của Phelps chứa định lý Bishop-Phelps và các ứng dụng của nó cho các hàm lồi và các toán tử đơn điệu [@phelps1993]. Trong $\mathbb{R}^n$, cuốn sách của Rockafellar trình bày đầy đủ các nón lùi xa và các ảnh đóng [@rockafellar1970].

Trong Mathlib, các định lý tách là `geometric_hahn_banach_open`, `geometric_hahn_banach_compact_closed` và `geometric_hahn_banach_point_closed` [@mathlib2026]. Một tập lồi đóng là giao của các nửa không gian theo `iInter_halfSpaces_eq`. Với một phép ghép cặp song tuyến tính, `LinearMap.polar` là tập cực tuyệt đối của một tập, và `PointedCone.dual` là nón đối ngẫu. Trong một không gian Hilbert, `ProperCone.hyperplane_separation'` tách một điểm khỏi một nón lồi đóng. `ProperCone.relative_hyperplane_separation` là @thm:csep-farkas cho một ánh xạ tuyến tính liên tục giữa các không gian Hilbert.
