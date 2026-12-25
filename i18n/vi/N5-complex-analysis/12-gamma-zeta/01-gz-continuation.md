---
title: Thác triển giải tích
source: content/N5-complex-analysis/12-gamma-zeta/01-gz-continuation.md
source_hash: "f1901842"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình thường được cho bởi một công thức chỉ có nghĩa trên một phần của mặt phẳng, chẳng hạn một chuỗi lũy thừa hoặc một tích phân. Mục này mô tả cách mở rộng một hàm như vậy từng bước một, và vì sao mỗi bước có nhiều nhất một kết quả.

## Phần tử hàm

::: definition def:gz-function-element (Phần tử hàm)
Một **phần tử hàm** là một cặp $(f, D)$, trong đó $D$ là một đĩa mở và $f$ chỉnh hình trên $D$. Một phần tử hàm $(g, E)$ là một **thác triển giải tích trực tiếp** của $(f, D)$ nếu $D \cap E \ne \emptyset$ và $f = g$ trên $D \cap E$.
:::

::: lean def:gz-function-element
:::

Giao của hai đĩa là lồi, nên nó liên thông. Theo [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), đĩa $E$ và các giá trị của $f$ trên một đĩa nhỏ trong $D \cap E$ xác định $g$. Vậy với một $E$ cho trước có nhiều nhất một thác triển trực tiếp. Quan hệ này đối xứng, nhưng không bắc cầu: $(g, E)$ có thể thác triển $(f, D)$ và $(h, F)$ có thể thác triển $(g, E)$, trong khi $f \ne h$ trên $D \cap F$. Trong @ex:gz-log-chain một dãy các thác triển trực tiếp của lôgarit quay về đĩa đầu tiên với các giá trị mới.

::: example ex:gz-geometric (Chuỗi hình học)
Chuỗi $f(z) = \sum_{n \ge 0} z^n$ có đĩa hội tụ $D(0, 1)$ và tổng $\frac{1}{1 - z}$. Tại $b = -\frac12$ khai triển của $\frac{1}{1 - z}$ là
$$ \frac{1}{1 - z} = \frac{1}{\frac32 - (z + \frac12)} = \sum_{n \ge 0} \Big( \frac23 \Big)^{n+1} \Big( z + \frac12 \Big)^n , $$
với bán kính $\frac32$. Vậy $(g, D(-\frac12, \frac32))$, với $g$ là chuỗi mới này, là một thác triển trực tiếp của $(f, D(0, 1))$, và đĩa mới vươn tới $-2$. Theo @thm:cps-recentering, chuỗi của $f$ khai triển lại quanh tâm $b$ luôn hội tụ trên $D(b, 1 - |b|)$. Bán kính của nó là khoảng cách từ $b$ tới điểm kỳ dị gần nhất, ở đây là $1$, nên nó có thể lớn hơn $1 - |b|$.
:::

Một dãy các bước như vậy mở rộng $f$ lên một tập lớn hơn. Mỗi bước dùng chuỗi của phần tử cuối cùng tại một tâm mới, và đĩa hội tụ của nó vươn xa tới điểm gần nhất mà tại đó hàm không thể chỉnh hình.

## Thác triển dọc một đường

::: definition def:gz-continuation-path (Thác triển dọc một đường)
Cho $\gamma \colon [0, 1] \to \mathbb{C}$ là một [[path|đường đi]]. Một **thác triển giải tích dọc một đường** $\gamma$ là một dãy hữu hạn các phần tử hàm $(f_0, D_0), \dots, (f_n, D_n)$ cùng với các điểm $0 = s_0 < s_1 < \dots < s_n = 1$ sao cho

1. $\gamma([s_j, s_{j+1}]) \subseteq D_j$ với $j < n$, và $\gamma(1) \in D_n$;
2. $(f_{j+1}, D_{j+1})$ là một thác triển trực tiếp của $(f_j, D_j)$ với $j < n$.

Ta nói rằng $(f_n, D_n)$ nhận được từ $(f_0, D_0)$ bằng thác triển dọc $\gamma$.
:::

::: lean def:gz-continuation-path
:::

Điểm $\gamma(s_{j+1})$ nằm trong $D_j$ và trong $D_{j+1}$, nên hai đĩa giao nhau. @fig:gz-chain cho thấy một dãy như vậy. Ở đây mỗi phần tử là một chuỗi lũy thừa, và mỗi đĩa nằm trong đĩa hội tụ của chuỗi tại tâm của nó.

::: figure fig:gz-chain {fig=n5-gz-chain width=0.55}
Một dãy các đĩa $D_0, \dots, D_5$ dọc đường $\gamma(s) = 4s + 1.2 i \sin(\pi s)$ từ $z_0 = 0$ tới $z_5 = 4$, với các tâm $z_j = \gamma(j/5)$. Các dấu chéo là các điểm kỳ dị của hàm. Mỗi đĩa có bán kính bằng $0.9$ lần bán kính vươn tới dấu chéo gần nhất, mỗi đoạn của đường từ $z_j$ tới $z_{j+1}$ nằm trong $D_j$, và mỗi tâm $z_{j+1}$ nằm trong $D_j$.
:::

## Tính duy nhất

Hai dãy dọc cùng một đường có thể dùng các đĩa khác nhau và các điểm $s_j$ khác nhau. Định lý tiếp theo nói rằng kết quả cuối cùng không phụ thuộc vào các lựa chọn này.

::: theorem thm:gz-uniqueness (Tính duy nhất của thác triển dọc một đường) {lean="none: needs a common subdivision of two continuations along a path; the proof is long"}
Cho $(f_0, D_0), \dots, (f_n, D_n)$ với các điểm $s_j$, và $(g_0, E_0), \dots, (g_m, E_m)$ với các điểm $t_k$, là hai thác triển dọc cùng một đường $\gamma$. Nếu $f_0 = g_0$ gần $\gamma(0)$, thì $f_n = g_m$ trên $D_n \cap E_m$.
:::

::: proof
Đặt $I_j = [s_j, s_{j+1}]$ với $j < n$ và $I_n = \{1\}$, và định nghĩa $J_k$ theo cùng cách từ các điểm $t_k$. Ta chứng minh bằng quy nạp theo $j + k$ khẳng định: nếu $I_j \cap J_k \ne \emptyset$, thì $f_j = g_k$ trên $D_j \cap E_k$. Tập này lồi và chứa một điểm của đường, nên nó là một miền. Theo định lý đồng nhất, chỉ cần chứng minh $f_j = g_k$ trên một đĩa nhỏ trong nó.

Với $j + k = 0$ đây là giả thiết. Cho $j + k > 0$ với $I_j \cap J_k \ne \emptyset$, và giả sử $s_j \ge t_k$; trường hợp kia tương tự với vai trò đổi chỗ. Khi đó $j \ge 1$ và $s_j \in J_k$, nên khoảng $I_{j-1}$, kết thúc tại $s_j$, giao $J_k$. Theo giả thiết quy nạp $f_{j-1} = g_k$ trên $D_{j-1} \cap E_k$. Điểm $p = \gamma(s_j)$ nằm trong $D_{j-1}$, $D_j$ và $E_k$. Trên một đĩa nhỏ quanh $p$ nằm trong cả ba tập, $f_j = f_{j-1} = g_k$. Vậy $f_j = g_k$ trên $D_j \cap E_k$.

Ở cuối $I_n = J_m = \{1\}$, và khẳng định cho $f_n = g_m$ trên $D_n \cap E_m$.
:::

Vậy phần tử cuối được xác định gần $\gamma(1)$ bởi phần tử đầu và đường. Trong Mathlib, định lý đồng nhất dùng ở đây là `AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq`.

::: example ex:gz-log-chain (Lôgarit dọc đường tròn)
Đặt $D_j = D(e^{2\pi i j/8}, 1)$ với $j = 0, \dots, 8$, và cho $f_0$ là lôgarit chính trên $D_0$ (@def:cps-principal-log). Không $D_j$ nào chứa $0$, nên trên mỗi $D_j$ có một nhánh của $\log z$. Chọn $f_{j+1}$ là nhánh bằng $f_j$ trên $D_j \cap D_{j+1}$. Với $\gamma(s) = e^{2\pi i s}$ và $s_j = j/8$, đây là một thác triển dọc $\gamma$, vì mỗi cung có góc $\frac{\pi}{4}$ nằm cách điểm đầu của nó một khoảng không quá $2 \sin \frac{\pi}{8} < 1$. Mỗi bước cộng thêm $\frac{\pi i}{4}$ vào giá trị tại tâm, nên $f_8(1) = 2\pi i$. Các đĩa $D_0$ và $D_8$ bằng nhau, nhưng $f_8 = f_0 + 2\pi i$. Vậy một thác triển quanh một đường đóng có thể quay về với các giá trị mới.
:::

::: check chk:gz-continuation
1. Tìm bán kính của chuỗi của $\frac{1}{1 - z}$ quanh $b = \frac{i}{2}$.
2. $(\operatorname{Log}(z), D(-1 + i, 1))$ có phải là một thác triển trực tiếp của $(\operatorname{Log}(z), D(-1 - i, 1))$ không? Giải thích.
3. Cho $f(z) = \sum_{n \ge 1} \frac{z^n}{n}$ trên $D(0, 1)$. $f$ là hàm nào của $z$, và tại điểm nào mọi thác triển của $f$ dừng lại?
:::
