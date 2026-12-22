---
title: Tính độc lập
source: content/D1-discrete-mathematics/15-probability/03-independence-finite.md
source_hash: "8c10eaae"
translator: agent
reviewed_by: ""
---

Hai biến cố độc lập khi việc biết một biến cố xảy ra không làm thay đổi xác suất của biến cố kia. Tính độc lập là tính chất giúp ta tính được các phép thử dài: với các biến cố độc lập, xác suất của “tất cả chúng” là một tích.

## Các biến cố độc lập

Nếu $\mathbb{P}(B) > 0$, điều kiện $\mathbb{P}(A \mid B) = \mathbb{P}(A)$ nói rằng $B$ không cho biết gì về $A$. Nhân với $\mathbb{P}(B)$ để được một dạng đối xứng theo $A$ và $B$ và không cần điều kiện nào về $\mathbb{P}(B)$.

::: definition def:independent-events (Các biến cố độc lập)
Hai biến cố $A$ và $B$ là **độc lập** khi $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. Các biến cố $A_1, \dots, A_k$ là độc lập khi
$$ \mathbb{P}(A_{i_1} \cap \dots \cap A_{i_m}) = \mathbb{P}(A_{i_1}) \cdots \mathbb{P}(A_{i_m}) $$
với mọi cách chọn các chỉ số $i_1 < \dots < i_m$ với $m \ge 2$. Chúng là độc lập từng đôi khi điều này đúng với $m = 2$.
:::

::: lean def:independent-events
:::

Tính độc lập là một tính chất của các con số, và nó có thể đúng với các biến cố trông có vẻ liên quan với nhau. Với hai con xúc xắc, gọi $A$ là “xúc xắc đỏ ra 6” và $S$ là “tổng bằng 7”. Khi đó $A \cap S = \{(6, 1)\}$, nên $\mathbb{P}(A \cap S) = 1/36 = \frac{1}{6} \cdot \frac{1}{6}$, và $A$ và $S$ độc lập. Với tổng 12 thay cho 7 thì chúng không độc lập: $\mathbb{P}(A \cap \{\text{tổng bằng } 12\}) = 1/36$, nhưng tích là $\frac{1}{6} \cdot \frac{1}{36}$.

::: proposition prop:dp-independent-complement (Phần bù giữ tính độc lập)
Nếu $A$ và $B$ độc lập, thì $A$ và $B^c$, $A^c$ và $B$, $A^c$ và $B^c$ cũng độc lập.
:::

::: proof
$A$ là hợp rời của $A \cap B$ và $A \cap B^c$, nên theo @prop:dp-rules, $\mathbb{P}(A \cap B^c) = \mathbb{P}(A) - \mathbb{P}(A) \, \mathbb{P}(B) = \mathbb{P}(A) \, \mathbb{P}(B^c)$. Đây là khẳng định thứ nhất. Khẳng định thứ hai là khẳng định thứ nhất khi đổi chỗ $A$ và $B$. Áp dụng khẳng định thứ nhất cho $A^c$ và $B$ để được khẳng định thứ ba.
:::

::: lean prop:dp-independent-complement
:::

::: example ex:dp-pairwise (Độc lập từng đôi nhưng không độc lập)
Tung hai đồng xu cân đối. Gọi $A$ là “đồng xu thứ nhất ra mặt ngửa”, $B$ là “đồng xu thứ hai ra mặt ngửa” và $C$ là “hai đồng xu ra cùng mặt”. Mỗi biến cố có xác suất $1/2$, và giao của hai biến cố bất kỳ trong số đó là kết cục đơn lẻ $HH$, với xác suất $1/4$. Vậy ba biến cố độc lập từng đôi. Nhưng $A \cap B \cap C = \{HH\}$ có xác suất $1/4$ chứ không phải $1/8$. Hai biến cố bất kỳ trong số đó quyết định biến cố thứ ba, nên ba biến cố gộp lại không độc lập.
:::

## Các phép thử độc lập

Một phép thử được lặp lại trong cùng điều kiện, và lần chạy này không ảnh hưởng tới lần chạy khác, cho một không gian tích. Các kết cục của nó là các dãy kết cục của từng lần chạy, và trọng số của một dãy là tích các trọng số của các thành phần của nó.

::: definition def:dp-product-space (Tích của các không gian hữu hạn)
Cho $(\Omega_1, p_1), \dots, (\Omega_n, p_n)$ là các không gian xác suất hữu hạn. Tích của chúng là không gian $\Omega = \Omega_1 \times \dots \times \Omega_n$ với các trọng số
$$ p(\omega_1, \dots, \omega_n) = p_1(\omega_1) \, p_2(\omega_2) \cdots p_n(\omega_n) . $$
:::

::: lean def:dp-product-space
:::

Các trọng số của tích có tổng bằng 1, vì tổng của các tích bằng tích của các tổng $\sum_{\omega_i} p_i(\omega_i) = 1$. Tích của $n$ bản sao của không gian $\{0, 1\}$ với các trọng số $p(1) = q$ và $p(0) = 1 - q$ là mô hình của $n$ phép thử độc lập, mỗi phép thử có xác suất thành công $q$. Mục 6 đếm số lần thành công trong đó.

::: proposition prop:dp-product-independent (Các tọa độ khác nhau thì độc lập)
Trong không gian tích, gọi $A_i$ là một biến cố chỉ phụ thuộc vào tọa độ $i$: $A_i = \{\omega : \omega_i \in E_i\}$ với một tập con $E_i \subseteq \Omega_i$. Khi đó các biến cố $A_1, \dots, A_n$ độc lập, và $\mathbb{P}(A_i) = \mathbb{P}_i(E_i)$.
:::

::: proof
Lấy các chỉ số $i_1 < \dots < i_m$, và đặt $E_i = \Omega_i$ với mỗi chỉ số $i$ khác. Giao $A_{i_1} \cap \dots \cap A_{i_m}$ là hộp $E_1 \times \dots \times E_n$. Tổng các trọng số tích trên một hộp bằng tích của các tổng:
$$ \sum_{\omega_1 \in E_1} \cdots \sum_{\omega_n \in E_n} p_1(\omega_1) \cdots p_n(\omega_n) = \prod_{i=1}^{n} \mathbb{P}_i(E_i) . $$
Các thừa số có $E_i = \Omega_i$ bằng 1. Với $m = 1$, điều này cho $\mathbb{P}(A_i) = \mathbb{P}_i(E_i)$, và trong trường hợp tổng quát, nó cho công thức tích của @def:independent-events.
:::

::: lean prop:dp-product-independent
:::

Hai con xúc xắc của @fig:sample-space-dice là tích của hai không gian đều trên $\{1, \dots, 6\}$. Vậy mọi biến cố về xúc xắc đỏ đều độc lập với mọi biến cố về xúc xắc xanh.

::: example ex:dp-series (Một chuỗi linh kiện)
Một máy chạy được khi cả 4 linh kiện của nó đều chạy được. Mỗi linh kiện chạy được với xác suất $0.95$, độc lập với các linh kiện khác. Khi đó máy chạy được với xác suất $0.95^4 \approx 0.815$. Một bản dự phòng của mỗi linh kiện, mắc song song, chỉ hỏng khi cả hai bản đều hỏng, với xác suất $0.05^2 = 0.0025$. Máy có dự phòng chạy được với xác suất $0.9975^4 \approx 0.990$.
:::

::: check chk:dp-independence
1. Rút một lá bài từ bộ bài 52 lá. Các biến cố “một lá cơ” và “một lá át” có độc lập không?
2. Hãy chỉ ra rằng một biến cố $A$ với $\mathbb{P}(A) = 0$ độc lập với mọi biến cố.
3. Hai biến cố rời nhau $A$ và $B$ có xác suất dương. Chúng có thể độc lập không?
:::
