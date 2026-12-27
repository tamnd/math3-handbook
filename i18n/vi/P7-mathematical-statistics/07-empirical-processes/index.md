---
title: "Quá trình thực nghiệm và các lớp Glivenko-Cantelli và Donsker"
source: content/P7-mathematical-statistics/07-empirical-processes/index.md
source_hash: "0ada50f0"
translator: agent
reviewed_by: ""
---

@fig:dnkc-two-samples cho thấy hai mẫu cỡ $50$ và các [[empirical-distribution-function|hàm phân phối thực nghiệm]] của chúng. Khoảng cách lớn nhất là $14/50$. Hai mẫu từ cùng một phân phối có thể khác nhau nhiều đến thế không? Chương này tìm phân phối của khoảng cách lớn nhất. Chương này xem các sai số của vô hạn trung bình như một hàm ngẫu nhiên duy nhất, gọi là [[empirical-process|quá trình thực nghiệm]].

::: figure fig:dnkc-two-samples {fig=p7-dnkc-two-samples width=0.8}
Hai mẫu mô phỏng, mỗi mẫu gồm $50$ giá trị, một mẫu từ $N(0, 1)$ (nét liền) và một mẫu từ $N(0.4, 1)$ (nét đứt). Các bậc thang là hàm phân phối thực nghiệm của hai mẫu. Đoạn thẳng đứng nét đậm đánh dấu khoảng cách lớn nhất, $14/50 = 0.28$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh một luật số lớn đều bằng các ngoặc hoặc bằng số phủ;
- chứng minh sự hội tụ yếu của các hàm ngẫu nhiên bằng tiêu chuẩn của chương;
- chỉ ra rằng một lớp là lớp Donsker;
- tính phân phối chính xác và phân phối giới hạn của khoảng cách lớn nhất giữa hai mẫu;
- tìm phân phối giới hạn của các phân vị bằng phương pháp delta phiếm hàm;
- tìm phân phối giới hạn hoặc tốc độ của một ước lượng M có tiêu chuẩn với điểm gãy hoặc bước nhảy.

## Kiến thức cần có

Chương 5: @thm:mzes-argmax. P2: @thm:desc-glivenko-cantelli, @thm:desc-dkw, @eq:perm-kolmogorov, @pit:perm-ks-estimated. P3: @thm:indep-kolmogorov-extension, @prop:slaw-iid-truncation, @def:wconv-weak, @thm:wconv-portmanteau, @thm:lind-multivariate. P8: @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume, @thm:vcu-symmetrization, @prop:vcu-tail, @prop:vcu-linear, @thm:vcu-covering, @eq:chn-exponential, @ex:chn-processes, @thm:chn-continuity. D1: @thm:reflection-principle.

Như trong Chương 5, $G_n f = \sqrt n \, (P_n f - P f)$. Chữ $F$ là một hàm bao (envelope) trong các Mục 7.2 đến 7.4, 7.7 và 7.8, trừ những chỗ mà bài viết gọi nó là hàm phân phối. Trong các mục khác, chữ này là một hàm phân phối. Chữ $K$ là hàm phân phối Kolmogorov, và $C$ là một hằng số.

Các chương trình nằm trong `examples/P7/empproc/`.
