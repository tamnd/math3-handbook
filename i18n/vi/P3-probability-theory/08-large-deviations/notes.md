---
title: Ghi chú
source: content/P3-probability-theory/08-large-deviations/notes.md
source_hash: "91fcc2d1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Filip Lundberg đưa ra mô hình một công ty bảo hiểm với các khoản bồi thường Poisson trong luận án năm 1903 của ông [@lundberg1903], và sau đó tìm ra cận mũ của @prop:ldev-lundberg. Harald Cramér nghiên cứu cùng bài toán này trong nhiều năm. Năm 1938, ông chứng minh định lý về trung bình mẫu nay mang tên ông, với phân phối nghiêng, về sau được gọi là phân phối liên hợp [@cramer1938]. Mục đích của ông là hiệu chỉnh xấp xỉ chuẩn ở xa trong đuôi, nơi các chuyên gia tính toán bảo hiểm cần đến nó.

Năm 1952, Herman Chernoff đưa ra cận $e^{-nI(x)}$ cho các kiểm định giữa hai giả thuyết, và tìm ra số mũ @eq:ldev-chernoff-information của kiểm định tốt nhất [@chernoff1952]. Năm 1963, Wassily Hoeffding chứng minh bất đẳng thức mang tên ông cho các số hạng bị chặn [@hoeffding1963]. Năm 1957, Ivan Sanov chứng minh định lý về phân phối thực nghiệm [@sanov1957]. Năm 1966, S. R. S. Varadhan đưa ra định nghĩa tổng quát của một nguyên lý độ lệch lớn, cùng với dáng điệu tiệm cận của các tích phân $\int e^{nF} \, d\nu_n$ mang tên ông [@varadhan1966].

## Đi tiếp từ đây

Chương 10 chứng minh lại bất đẳng thức Lundberg bằng một martingale, và đưa ra các cận mũ cho các martingale có số gia bị chặn, mở rộng bất đẳng thức Hoeffding. Chương 13 giới thiệu chuyển động Brown. Một nguyên lý độ lệch lớn cho các quỹ đạo của nó, do Schilder đưa ra, mô tả quỹ đạo ít tốn kém nhất từ một điểm đến một điểm khác, và cùng ý tưởng đó chi phối các giới hạn nhiễu nhỏ của các hệ động lực ngẫu nhiên. Trong vật lý thống kê, @thm:ldev-contraction và @exr:ldev-gibbs-die giải thích vì sao một hệ lớn ở trạng thái cân bằng có phân phối Gibbs. Tập P5 về lý thuyết thông tin dùng phương pháp kiểu cho mã hóa và cho kiểm định.

## Sách khác

Rick Durrett (2019) trình bày định lý Cramér với một chứng minh ngắn [@durrett2019, Section 2.7]. Cuốn sách của Amir Dembo và Ofer Zeitouni (1998) là sách kinh điển về độ lệch lớn. Sách này chứng minh định lý Cramér mà không cần điều kiện nào trên $\Lambda$, định lý Sanov trên các không gian Ba Lan, nguyên lý co và bổ đề Varadhan, với nhiều ứng dụng [@dembozeitouni1998]. Tập hai của William Feller trình bày bài toán phá sản và phương trình đổi mới đứng sau công thức chính xác cho $\psi(u)$ [@feller1971].

## Lean

Mathlib định nghĩa hàm sinh mômen `ProbabilityTheory.mgf` và hàm sinh tích lũy `ProbabilityTheory.cgf` trong tệp `Moments/Basic.lean`. Cận Chernoff là `measure_ge_le_exp_mul_mgf`, với biến thể `measure_ge_le_exp_cgf`, và quy tắc cho tổng độc lập là `iIndepFun.mgf_sum`; @exr:ldev-lean kết hợp chúng. Độ đo nghiêng là `MeasureTheory.Measure.tilted`. Tệp `Moments/Tilted.lean` chứng minh rằng kỳ vọng của phân phối nghiêng là đạo hàm của hàm sinh tích lũy (`integral_tilted_mul_self`), và phương sai của nó là đạo hàm cấp hai (`variance_tilted_mul`), như trong phần 1 của @prop:ldev-tilted-mean. Entropy tương đối là `InformationTheory.klDiv`. Biến đổi Legendre của $\Lambda$, định lý Cramér và định lý Sanov chưa được tìm thấy trong Mathlib.
