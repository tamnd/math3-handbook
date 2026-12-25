---
title: Công thức xác suất toàn phần và công thức Bayes
source: content/P1-probability/02-conditional-probability/02-cp-total-bayes.md
source_hash: "9c5f501b"
translator: agent
reviewed_by: ""
---

Trong @ex:cp-urn, ta tìm được $\mathbb{P}(R_2 \mid R_1) = 1/2$ bằng cách đếm các cặp. Nhưng ta đã biết điều đó trước khi đếm: sau khi một quả đỏ được lấy ra, một nửa số bóng còn lại màu đỏ. Thường thì mô tả của một phép thử cho trực tiếp các xác suất có điều kiện, và ta muốn tìm các xác suất thông thường. Muốn vậy, ta đảo định nghĩa lại:
$$\mathbb{P}(A \cap B) = \mathbb{P}(B) \, \mathbb{P}(A \mid B) \quad \text{khi } \mathbb{P}(B) > 0.$$
Vậy $\mathbb{P}(R_1 \cap R_2) = \frac{3}{5} \cdot \frac{1}{2} = \frac{3}{10}$, đúng bằng $6/20$ của phép đếm. Đây là quy tắc nhân. Với nhiều hơn hai biến cố, ta áp dụng nó lặp đi lặp lại.

::: proposition prop:cp-multiplication-rule (Quy tắc nhân)
Cho $A_1, \dots, A_n$ là các biến cố với $\mathbb{P}(A_1 \cap \dots \cap A_{n-1}) > 0$. Khi đó
$$\mathbb{P}(A_1 \cap \dots \cap A_n) = \mathbb{P}(A_1) \, \mathbb{P}(A_2 \mid A_1) \, \mathbb{P}(A_3 \mid A_1 \cap A_2) \cdots \mathbb{P}(A_n \mid A_1 \cap \dots \cap A_{n-1}).$$
:::

::: proof
Mỗi giao $A_1 \cap \dots \cap A_k$ với $k \le n - 1$ chứa $A_1 \cap \dots \cap A_{n-1}$, nên theo tính đơn điệu nó có xác suất dương, và mọi xác suất có điều kiện trong công thức đều được định nghĩa. Ta quy nạp theo $n$. Với $n = 1$, công thức nói rằng $\mathbb{P}(A_1) = \mathbb{P}(A_1)$. Giả sử công thức đúng với $n - 1$ biến cố, và đặt $C = A_1 \cap \dots \cap A_{n-1}$. Theo định nghĩa của $\mathbb{P}(A_n \mid C)$, ta có $\mathbb{P}(C \cap A_n) = \mathbb{P}(C) \, \mathbb{P}(A_n \mid C)$. Thay $\mathbb{P}(C)$ bằng tích mà công thức cho $n - 1$ biến cố cho ta.
:::

::: lean prop:cp-multiplication-rule
:::

::: example ex:cp-three-hearts (Ba lá cơ)
Chia ba lá bài từ một cỗ bài đã xáo. Gọi $H_k$ là biến cố “lá thứ $k$ là lá cơ”. Trước lá thứ nhất, có 13 lá cơ trong 52 lá. Khi biết $H_1$, có 12 lá cơ trong 51 lá, và khi biết $H_1 \cap H_2$, có 11 lá cơ trong 50 lá. Vậy
$$\mathbb{P}(H_1 \cap H_2 \cap H_3) = \frac{13}{52} \cdot \frac{12}{51} \cdot \frac{11}{50} = \frac{1716}{132600} \approx 0.0129.$$
:::

## Công thức xác suất toàn phần {#sec:cp-total-probability}

Thường thì ta không tính được $\mathbb{P}(A)$ ngay, nhưng ta tính được nó trong từng trường hợp. Một [[partition]] của $\Omega$ thành các biến cố là một họ hữu hạn hoặc đếm được $B_1, B_2, \dots$ gồm các biến cố đôi một rời nhau có hợp bằng $\Omega$. Đúng một trong các trường hợp $B_i$ xảy ra. @fig:cp-total-probability vẽ một biến cố $A$ bị một phân hoạch cắt thành các mảnh $A \cap B_i$.

::: figure fig:cp-total-probability {fig=p1-total-probability width=0.8}
Một phân hoạch $B_1, \dots, B_4$ của không gian mẫu và một biến cố $A$ (tô màu nhấn). Các mảnh $A \cap B_i$ rời nhau, nên $\mathbb{P}(A)$ là tổng các xác suất của chúng, và mỗi mảnh có xác suất $\mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$.
:::

::: theorem thm:total-probability (Công thức xác suất toàn phần)
Cho $B_1, B_2, \dots$ là một phân hoạch hữu hạn hoặc đếm được của $\Omega$ thành các biến cố với $\mathbb{P}(B_i) > 0$ với mọi $i$. Khi đó với mọi biến cố $A$,
$$\mathbb{P}(A) = \sum_{i} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i).$$
:::

::: proof
Các tập $A \cap B_i$ đôi một rời nhau, vì các $B_i$ đôi một rời nhau. Hợp của chúng là $A \cap \bigcup_i B_i = A \cap \Omega = A$. Tính cộng tính đếm được (hoặc tính cộng tính hữu hạn, với một phân hoạch hữu hạn) cho $\mathbb{P}(A) = \sum_i \mathbb{P}(A \cap B_i)$, và $\mathbb{P}(A \cap B_i) = \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$ theo quy tắc nhân.
:::

::: lean thm:total-probability
:::

Chuỗi trong định lý có các số hạng không âm, nên tổng của nó không phụ thuộc vào thứ tự các số hạng (N1, Chương 4). Một phân hoạch cũng có thể chứa các biến cố có xác suất $0$; ta bỏ chúng ra khỏi tổng, vì với chúng $\mathbb{P}(A \cap B_i) \le \mathbb{P}(B_i) = 0$.

::: example ex:cp-random-number-of-rolls (Một số lần gieo ngẫu nhiên)
Tung một đồng xu cân đối đến khi ra mặt ngửa lần đầu, và gọi $N$ là số lần tung. Sau đó gieo một con xúc xắc cân đối $N$ lần. Xác suất để không lần nào ra mặt 6 là bao nhiêu?

Đặt $B_n = \{N = n\}$ với $n = 1, 2, \dots$. Mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$ khi $n - 1$ lần tung đầu đều ra mặt sấp và lần tung thứ $n$ ra mặt ngửa, nên $\mathbb{P}(B_n) = 2^{-n}$ (@sec:cp-trials làm cho điều này chính xác). Các biến cố này rời nhau, và tổng các xác suất của chúng là $\sum_{n \ge 1} 2^{-n} = 1$, nên biến cố không bao giờ ra mặt ngửa có xác suất $0$, và ta có thể bỏ nó đi. Khi biết $B_n$, con xúc xắc được gieo $n$ lần, và xác suất để không lần nào ra mặt 6 là $(5/6)^n$. Công thức xác suất toàn phần và chuỗi hình học cho
$$\mathbb{P}(\text{không có mặt 6}) = \sum_{n=1}^{\infty} \Big(\frac{5}{6}\Big)^n \Big(\frac{1}{2}\Big)^n = \sum_{n=1}^{\infty} \Big(\frac{5}{12}\Big)^n = \frac{5/12}{1 - 5/12} = \frac{5}{7}.$$
Ở đây phân hoạch là vô hạn, và chính tính cộng tính đếm được làm cho phép tính này hợp lệ.
:::

## Công thức Bayes {#sec:cp-bayes-rule}

Công thức xác suất toàn phần đi từ các nguyên nhân $B_i$ đến kết quả $A$. Công thức Bayes đi ngược lại, từ một kết quả quan sát được đến xác suất của từng nguyên nhân.

::: theorem thm:bayes (Công thức Bayes)
Cho $B_1, B_2, \dots$ là một phân hoạch hữu hạn hoặc đếm được của $\Omega$ thành các biến cố có xác suất dương, và cho $A$ là một biến cố với $\mathbb{P}(A) > 0$. Khi đó với mọi $j$,
$$\mathbb{P}(B_j \mid A) = \frac{\mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)}{\sum_i \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)}.$$
:::

::: proof
Theo định nghĩa và quy tắc nhân, $\mathbb{P}(B_j \mid A) = \mathbb{P}(A \cap B_j)/\mathbb{P}(A) = \mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)/\mathbb{P}(A)$. Công thức xác suất toàn phần viết mẫu số $\mathbb{P}(A)$ thành tổng đó.
:::

::: lean thm:bayes
:::

Với hai trường hợp $B$ và $B^c$, công thức có dạng
$$\mathbb{P}(B \mid A) = \frac{\mathbb{P}(A \mid B) \, \mathbb{P}(B)}{\mathbb{P}(A \mid B) \, \mathbb{P}(B) + \mathbb{P}(A \mid B^c) \, \mathbb{P}(B^c)}.$$
Số $\mathbb{P}(B)$ là xác suất của nguyên nhân trước khi ta thấy $A$, còn $\mathbb{P}(B \mid A)$ là xác suất của nó sau đó. Các nhà thống kê gọi chúng là xác suất tiên nghiệm và xác suất hậu nghiệm.

::: example ex:cp-screening (Xét nghiệm sàng lọc)
Bây giờ ta làm lại ví dụ ở đầu chương bằng công thức này. Gọi $D$ là biến cố “người đó mắc bệnh” và $T$ là biến cố “xét nghiệm dương tính”. Dữ liệu cho $\mathbb{P}(D) = 0.02$, $\mathbb{P}(T \mid D) = 0.95$ và $\mathbb{P}(T \mid D^c) = 0.05$. @fig:cp-bayes-tree vẽ các số này thành một cây: tầng thứ nhất tách theo $D$, tầng thứ hai tách theo $T$, và mỗi lá mang tích các xác suất dọc theo đường đi tới nó. Khi đó
$$\mathbb{P}(D \mid T) = \frac{0.95 \cdot 0.02}{0.95 \cdot 0.02 + 0.05 \cdot 0.98} = \frac{0.019}{0.019 + 0.049} = \frac{19}{68} \approx 0.279.$$
Các số đếm của @fig:cp-natural-frequencies chính là các số này nhân với 1000. Xác suất tiên nghiệm $0.02$ nhỏ, nên số ca dương tính giả của nhóm người khỏe lớn vượt quá số ca dương tính thật của nhóm người bệnh nhỏ.
:::

::: figure fig:cp-bayes-tree {fig=p1-bayes-tree width=0.85}
Xét nghiệm sàng lọc dưới dạng một cây. Mỗi cạnh mang một xác suất có điều kiện, và theo quy tắc nhân, mỗi lá mang xác suất của đường đi tới nó. Hai lá có xét nghiệm dương tính (tô màu nhấn) có xác suất $0.019$ và $0.049$; công thức Bayes chia số thứ nhất cho tổng của chúng.
:::

::: example ex:cp-three-coins (Đó là đồng xu nào?)
Một túi đựng ba đồng xu: một đồng xu cân đối, một đồng xu có hai mặt ngửa, và một đồng xu ra mặt ngửa với xác suất $3/4$. Bạn lấy ngẫu nhiên một đồng xu và tung nó một lần. Đồng xu ra mặt ngửa. Xác suất để bạn đang cầm đồng xu có hai mặt ngửa là bao nhiêu?

Gọi $C_1, C_2, C_3$ là ba cách chọn, mỗi cách có xác suất $1/3$, và gọi $H$ là biến cố “lần tung ra mặt ngửa”. Khi đó $\mathbb{P}(H \mid C_1) = 1/2$, $\mathbb{P}(H \mid C_2) = 1$ và $\mathbb{P}(H \mid C_3) = 3/4$. Công thức Bayes cho
$$\mathbb{P}(C_2 \mid H) = \frac{1 \cdot \frac{1}{3}}{\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + \frac{3}{4} \cdot \frac{1}{3}} = \frac{1}{\frac{1}{2} + 1 + \frac{3}{4}} = \frac{4}{9}.$$
Mặt ngửa đã nâng xác suất của đồng xu hai mặt ngửa từ $1/3$ lên $4/9$, và hạ xác suất của đồng xu cân đối từ $1/3$ xuống $2/9$.
:::

::: pitfall
Đừng quên xác suất tiên nghiệm. Một xét nghiệm với $\mathbb{P}(T \mid D) = 0.95$ phát hiện bệnh tốt, nhưng $\mathbb{P}(D \mid T)$ còn phụ thuộc vào $\mathbb{P}(D)$. Nếu bỏ qua $\mathbb{P}(D)$, bạn hoàn toàn không tính được $\mathbb{P}(D \mid T)$. Một cách kiểm tra nhanh: vẽ cây, hoặc viết các số đếm cho 1000 hay 100000 người, rồi đọc câu trả lời như một tỉ lệ trong một nhóm.
:::

::: check chk:cp-total-bayes
1. Hộp 1 chứa 2 quả bóng đỏ và 3 quả bóng xanh, hộp 2 chứa 4 quả đỏ và 1 quả xanh. Chọn một hộp bằng cách tung một đồng xu cân đối, rồi rút một quả bóng. Tìm xác suất để quả bóng màu đỏ.
2. Trong câu 1, quả bóng rút ra màu đỏ. Tìm xác suất để nó được rút từ hộp 2.
3. Trong một nhóm bệnh nhân có triệu chứng, bệnh có $\mathbb{P}(D) = 0.5$, và ta dùng xét nghiệm của @ex:cp-screening. Tìm $\mathbb{P}(D \mid T)$, và so sánh với $0.279$.
:::
