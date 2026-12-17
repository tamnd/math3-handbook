---
title: Tần số tương đối
source: content/S13-data-and-chance/08-experiments/01-frq-relative.md
source_hash: "7421555e"
translator: agent
reviewed_by: ""
---

Leo gieo một con xúc xắc 60 lần. Mỗi lần gieo là một lần lặp lại cùng một phép thử, và bạn ấy ghi kết quả của mỗi lần gieo vào một bảng kiểm đếm. Bạn ấy muốn so sánh bảng kiểm đếm của mình với các xác suất của Chương 7.

## Phép thử và tần số tương đối

::: definition def:frq-relative (Phép thử và tần số tương đối) {lean="none: the school name for a repeat of an experiment, and the share of the repeats in which an event happens"}
Mỗi lần lặp lại một phép thử cũng được gọi là một **phép thử**; khi đếm chúng, ta nói “lần thử”. Giả sử một biến cố A xảy ra $f$ lần trong $n$ lần thử. Khi đó **tần số tương đối** của A là
$$\frac{f}{n} = \frac{\text{số lần thử mà A xảy ra}}{\text{số tất cả các lần thử}}.$$
:::

Số $f$ là tần số của A, như ở Chương 1. Tần số tương đối so sánh nó với số lần thử. Giống như một xác suất, ta có thể viết nó dưới dạng phân số, số thập phân hoặc phần trăm.

@fig:frq-die60 cho thấy các tần số của 60 lần gieo của Leo.

::: figure fig:frq-die60 {fig=s13-frq-die60 width=0.85}
60 lần gieo con xúc xắc của Leo. Các mặt từ 1 đến 6 xuất hiện 8, 11, 9, 12, 7 và 13 lần. Đường nét đứt ở 10 là một phần sáu của 60.
:::

::: example ex:frq-die (60 lần gieo của Leo)
Mặt 6 xuất hiện 13 lần trong 60 lần thử, nên tần số tương đối của nó là $\tfrac{13}{60} \approx 0.22$. Xác suất của nó là $\tfrac{1}{6} \approx 0.17$. Một số chẵn xuất hiện $11 + 12 + 13 = 36$ lần, nên tần số tương đối của nó là $\tfrac{36}{60} = 0.6$, trong khi xác suất của nó là 0.5. Các tần số tương đối gần các xác suất, nhưng không bằng chúng.
:::

Một xác suất là một số mà ta tìm trước phép thử, từ các kết quả. Một tần số tương đối là một số mà ta tìm sau các lần thử, từ dữ liệu. 60 lần gieo khác cho các tần số tương đối khác, nhưng các xác suất vẫn giữ nguyên.

## Các tần số tương đối có tính chất như các xác suất

::: proposition prop:frq-rf (Các quy tắc cho tần số tương đối)
Xét $n$ lần thử của một phép thử.

1. Tần số tương đối của mọi biến cố đều từ 0 đến 1.
2. Tần số tương đối của “không A” bằng 1 trừ tần số tương đối của A.
3. Khi mỗi lần thử cho đúng một trong các kết quả, các tần số tương đối của tất cả các kết quả cộng lại bằng 1.
:::

::: proof
1. Giả sử A xảy ra trong $f$ của $n$ lần thử. Khi đó $f$ là một số tự nhiên với $0 \leq f \leq n$. Chia cho số dương $n$: $0 \leq \tfrac{f}{n} \leq 1$.

2. Trong mỗi lần thử, A xảy ra hoặc “không A” xảy ra, và không bao giờ cả hai. Vậy “không A” xảy ra trong $n - f$ lần thử, và tần số tương đối của nó là $\tfrac{n - f}{n} = 1 - \tfrac{f}{n}$.

3. Giả sử các kết quả xảy ra $f_1, f_2, \ldots, f_k$ lần. Mỗi lần thử được đếm một lần, trong tần số của kết quả của nó, nên $f_1 + f_2 + \ldots + f_k = n$. Chia cho $n$: các tần số tương đối cộng lại bằng $\tfrac{n}{n} = 1$.
:::

Chứng minh này giống các chứng minh của @sec:prb-scale và @sec:prb-not ở Chương 7, với các lần thử thay cho các kết quả. Vì vậy ta có thể kiểm tra một bảng tần số tương đối bằng cùng các quy tắc như một bảng xác suất.

::: example ex:frq-one-toss (Một phản ví dụ: một lần tung)
Mai tung một đồng xu một lần và được mặt ngửa. Tần số tương đối của mặt ngửa là $\tfrac{1}{1} = 1$. Điều đó không làm cho mặt ngửa trở thành chắc chắn. Một lần thử cho tần số tương đối 0 hoặc 1, và nó gần như không nói gì về xác suất. Một tần số tương đối nói được nhiều hơn khi số lần thử lớn.
:::

::: example ex:frq-spinner (Một vòng quay có bốn màu)
Mai quay một vòng quay 40 lần. Bạn ấy được màu đỏ 15 lần, xanh lam 11 lần, trắng 9 lần và đen 5 lần. Hãy tìm tần số tương đối của mỗi màu và của “không đỏ”.

Bước 1. Tìm số lần thử: $15 + 11 + 9 + 5 = 40$.

Bước 2. Chia mỗi tần số cho 40: đỏ $\tfrac{15}{40} = 0.375$, xanh lam $\tfrac{11}{40} = 0.275$, trắng $\tfrac{9}{40} = 0.225$ và đen $\tfrac{5}{40} = 0.125$.

Bước 3. Kiểm tra bằng @prop:frq-rf: $0.375 + 0.275 + 0.225 + 0.125 = 1$.

Bước 4. Tần số tương đối của “không đỏ” là $1 - 0.375 = 0.625$. Kiểm tra: $11 + 9 + 5 = 25$ và $\tfrac{25}{40} = 0.625$.
:::

::: pitfall pit:frq-wrong-total (Hãy chia cho số lần thử, không chia cho số kết quả)
Leo được mặt 6 mười ba lần. Bạn ấy viết tần số tương đối là $\tfrac{13}{6}$, vì con xúc xắc có 6 mặt. Số đó lớn hơn 1, nên theo @prop:frq-rf, nó không thể là một tần số tương đối. Mẫu số là số lần thử, 60, chứ không phải số kết quả.
:::

::: check chk:frq-relative
1. Tung một đồng xu 50 lần và được 28 lần mặt ngửa. Hãy tìm tần số tương đối của mặt ngửa và của mặt sấp.
2. Trong 80 lần quay, một vòng quay cho màu đỏ 34 lần. Hãy tìm tần số tương đối của màu đỏ dưới dạng số thập phân và dưới dạng phần trăm.
3. Hãy dùng @fig:frq-die60. Tìm tần số tương đối của “một số nhỏ hơn 3”.
4. Mai viết các tần số tương đối 0.4, 0.35 và 0.3 cho ba màu của một vòng quay. Hãy giải thích vì sao bạn ấy đã nhầm.
:::
