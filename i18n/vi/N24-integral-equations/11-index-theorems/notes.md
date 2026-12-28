---
title: "Ghi chú"
source: content/N24-integral-equations/11-index-theorems/notes.md
source_hash: "5ae00036"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1920, Fritz Noether nghiên cứu các phương trình tích phân kỳ dị có hệ số liên tục [@noether1920f]. Ông nhận thấy rằng cả hai số đều hữu hạn, số hằng số tự do và số điều kiện, và ông tính được hiệu của chúng. Vì thế, trong các tài liệu tiếng Đức và tiếng Nga, toán tử Fredholm còn được gọi là toán tử Noether [@bottchersilbermann2006]. Bài tổng quan [@arici2020] nói rằng định lý về $\operatorname{ind} T(a)$ là của Noether, và rằng Gohberg và Krein đã tìm lại định lý này một cách độc lập.

Trong một thời gian dài, chỉ các phương trình tích phân mới có chỉ số. John Calkin nghiên cứu thương của $B(H)$ theo các toán tử compact năm 1941 [@calkin1941]. Frederick Atkinson đưa chỉ số vào lý thuyết các toán tử tổng quát. Bài báo của ông đến tòa soạn tạp chí năm 1948 và được in năm 1951 [@atkinson1951]. Trong bài báo có nghịch đảo modulo các toán tử hạng hữu hạn, chỉ số của một tích, và định lý rằng một thay đổi nhỏ hoặc một thay đổi compact không làm thay đổi chỉ số. Bài báo có trích dẫn Noether, và nó kết thúc với thương của các toán tử bị chặn theo các toán tử compact.

Israel Gohberg và Mark Krein viết một bài tổng quan dài về chỉ số của các toán tử tuyến tính [@gohbergkrein1960] và một bài báo về hệ phương trình Wiener-Hopf [@gohbergkrein1960a]. Cả hai được xuất bản bằng tiếng Anh năm 1960. Bài báo của Krein về trường hợp một phương trình được dịch năm 1962 [@krein1962]. Đó là nguồn của Chương 9.

Lewis Coburn công bố bổ đề của ông năm 1966 [@coburn1966]. Đó là một bước trong một nghiên cứu về *phổ Weyl* của các toán tử Toeplitz [@camara2018]. Đây là tập các điểm mà không thay đổi compact nào loại được khỏi phổ. Nhờ bổ đề, ta thấy rằng với một toán tử Toeplitz, tập này là cả phổ. Giả sử $T(a) - \lambda + K$ khả nghịch với một toán tử compact $K$. Khi đó $T(a) - \lambda$ là một toán tử Fredholm có chỉ số 0, nên $a \ne \lambda$. Theo bổ đề, $T(a) - \lambda$ khả nghịch. Với các ký hiệu liên tục, đây là @exr:gkrn-essential.

Định lý năm 1963 của Atiyah và Singer [@atiyahsinger1963] nói về các toán tử eliptic trên đa tạp (@sec:gkrn-link-elliptic). Bài tổng quan [@arici2020] gọi định lý chỉ số cho đường tròn là một tiền thân của định lý này.

## Đi tiếp từ đây

Chương 12 giải các phương trình tích phân bằng máy tính. Một phương pháp số cho phương trình $Au = g$ thay $A$ bằng các ma trận, và với các ma trận có số hàng bằng số cột, chỉ số luôn bằng 0. Vậy một phương pháp cho một phương trình kỳ dị trước hết cần chỉ số, rồi cần đúng số ẩn bổ sung hoặc số điều kiện bổ sung.

Cuốn Lý thuyết chỉ số, hiện còn trong kế hoạch, chứng minh định lý cho các toán tử eliptic. Công thức vết của @sec:gkrn-trace cũng có vị trí của nó ở đó, với các vết từ phương trình nhiệt. Cuốn N12 nghiên cứu phổ cốt yếu của các toán tử tự liên hợp.

## Sách khác

Cuốn [@bottchersilbermann2006] có các kết quả của chương này cho nhiều lớp ký hiệu khác nữa, trong đó có các ký hiệu có bước nhảy trên các không gian $H^p$ và $\ell^p$, và có một chương về phương pháp cắt hữu hạn. Cuốn [@douglas1998] là một giáo trình đi từ các đại số Banach đến các toán tử Toeplitz. Chương 5 của cuốn này viết về các toán tử Fredholm và chỉ số, và Chương 7 viết về các toán tử Toeplitz. Cuốn [@kress2014] trình bày các phương trình tích phân kỳ dị trong các không gian hàm Hölder, và luôn gần với các ứng dụng.

Trong Mathlib [@mathlib2026], một toán tử bị chặn có chỉ số là `ContinuousLinearMap.IsFredholm`. Định lý `ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse` là sự tương đương của các phần 1 và 2 trong @thm:gkrn-atkinson. Chỉ số là `LinearMap.index`, và `ContinuousLinearMap.IsFredholm.index_comp` là chỉ số của một tích. Mathlib có các toán tử compact dưới tên `IsCompactOperator`, nhưng không có phần 3 của định lý và không có tính bất biến của chỉ số khi cộng thêm một toán tử compact. Mathlib không có không gian Hardy trên đường tròn và không có toán tử Toeplitz.
