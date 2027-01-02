---
title: "Ghi chú"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/notes.md
source_hash: "896e0b65"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hai bài báo năm 1948 của Kolchin trên tạp chí Annals of Mathematics nghiên cứu các nhóm ma trận xác định bởi các phương trình đa thức. Bài thứ nhất xuất phát từ lý thuyết Galois của các phương trình vi phân tuyến tính [@kolchin1948]. Milne ghi chú, theo Borel, rằng về thực chất phân tích Jordan của @thm:jdgr-jordan có từ bài thứ hai trong hai bài báo này [@milne2015a, Aside 11.23]. Ông cũng trích lời Humphreys về lịch sử [@milne2015a, Aside 11.24]. Theo lời kể đó, hai bài báo của Kolchin năm 1948 đã mở đầu hướng nghiên cứu này. Sau đó cuốn sách năm 1951 của Chevalley và xêmina phân loại của ông từ năm 1956 đến năm 1958 đã làm cho các kết quả này trở thành nền tảng của mọi công trình về sau. Humphreys cũng chỉ ra sự kiện rằng phần nửa đơn và phần lũy đơn được định nghĩa một cách nội tại trong mỗi nhóm đại số tuyến tính liên thông. Sự kiện này là phần 1 của @thm:jdgr-jordan.

Milne chứng minh định lý Kolchin trên mỗi trường, bằng định lý tâm hóa tử kép, và ông chuyển sang bao đóng đại số như trong @exr:jdgr-burnside-real [@milne2015a, Proposition 15.1]. Chứng minh của ta thay định lý tâm hóa tử kép bởi định lý Burnside về đại số ma trận, và thay iđêan hai phía của ông bởi lập luận về vết.

Milne chứng minh @thm:jdgr-jordan qua họ mọi biểu diễn [@milne2015a, Theorem 11.17]. Chứng minh của Mục 3.3 qua các phép tịnh tiến phải trên $k[G]$ làm việc với một biểu diễn, là biểu diễn chính quy.

## Mathlib

Trong Mathlib [@mathlib2026], phân tích Jordan-Chevalley của một tự đồng cấu của một không gian hữu hạn chiều trên một trường hoàn thiện là `Module.End.exists_isNilpotent_isSemisimple`. Kết quả này cho hai phần trong đại số con sinh bởi tự đồng cấu đó. Vị từ `Module.End.IsSemisimple` nói rằng mỗi không gian con bất biến có một phần bù bất biến. Trên một trường đóng đại số, điều này giống như "chéo hóa được". Định lý trù mật của Jacobson là `jacobson_density`. Mathlib không có nhóm đại số tuyến tính như một đa tạp có luật nhóm, và không có phân tích Jordan của một toán tử hữu hạn địa phương trên một không gian vô hạn chiều. Vì vậy thẻ lean của mọi kết quả trong chương này bắt đầu bằng `none:` và nêu lý do. @exr:jdgr-lean dùng phân tích trong số chiều hữu hạn.

## Sách khác

Các bài giảng của Milne về nhóm đại số [@milne2015a] trình bày phân tích Jordan và định lý Kolchin cho các lược đồ nhóm kiểu hữu hạn trên một trường. Ở đó phân tích nằm trong Chương 11, các nhóm lũy đơn nằm trong Chương 15, và hàm mũ của @exr:jdgr-log-unipotent là Proposition 15.31.
