---
title: Biểu diễn của quiver
source: content/A6-modules/01-modules-over-rings/06-lmod-quivers.md
source_hash: "c154087d"
translator: agent
reviewed_by: ""
---

Một $k[x]$-môđun là một không gian vectơ cùng một ma trận. Điều gì xảy ra nếu có nhiều ma trận, không chịu điều kiện nào, đi giữa nhiều không gian? Một quiver ghi lại hình dạng của dữ liệu như vậy, và đại số đường đi của nó là vành mà các môđun trên nó chính là dữ liệu đó.

## Quiver và các biểu diễn của nó

Một **quiver** $Q$ là một đồ thị có hướng: một tập hữu hạn các đỉnh, một tập hữu hạn các mũi tên, và với mỗi mũi tên $a$ một đỉnh nguồn $s(a)$ và một đỉnh đích $t(a)$. Ta cho phép có khuyên và có nhiều mũi tên giữa cùng hai đỉnh. Ba quiver sau sẽ xuất hiện nhiều lần:

- $A_2$: hai đỉnh $1$ và $2$ và một mũi tên $1 \to 2$.
- Quiver khuyên: một đỉnh và một mũi tên từ đỉnh đó tới chính nó.
- Quiver Kronecker: hai đỉnh và hai mũi tên $1 \to 2$.

::: definition def:lmod-quiver-representation (Biểu diễn của quiver)
Cho $Q$ là một quiver và $k$ là một trường. Một **biểu diễn của quiver** $Q$ trên $k$ là một cách chọn một không gian vectơ $V_i$ cho mỗi đỉnh $i$ và một ánh xạ tuyến tính $V_a : V_{s(a)} \to V_{t(a)}$ cho mỗi mũi tên $a$. Một cấu xạ $f : V \to W$ giữa các biểu diễn là một cách chọn các ánh xạ tuyến tính $f_i : V_i \to W_i$ với $f_{t(a)} V_a = W_a f_{s(a)}$ cho mỗi mũi tên $a$. Vectơ số chiều của $V$ liệt kê các số $\dim V_i$.
:::

::: lean def:lmod-quiver-representation
:::

Khi mọi $V_i$ có số chiều hữu hạn, một biểu diễn là một danh sách ma trận, mỗi mũi tên một ma trận, có cỡ phù hợp. Một biểu diễn của quiver khuyên là một không gian $V$ cùng một ma trận $A : V \to V$, tức là một $k[x]$-môđun. Một cấu xạ là một ma trận $f$ với $fA = Bf$, tức là một đồng cấu của các $k[x]$-môđun. Một biểu diễn của quiver Kronecker là một cặp ma trận $A, B : V_1 \to V_2$, không chịu điều kiện nào cả.

Tổng trực tiếp được lấy theo từng đỉnh: $(V \oplus W)_i = V_i \oplus W_i$, với các ma trận chéo khối trên các mũi tên. Một biểu diễn là không phân tích được nếu nó khác không và không là tổng trực tiếp của hai biểu diễn khác không.

## Quiver có một mũi tên

Các biểu diễn của $A_2$ là các ma trận $A : V_1 \to V_2$. Ở đây ta có thể liệt kê hết chúng (@fig:lmod-quiver).

::: proposition prop:lmod-two-vertex (Biểu diễn của một mũi tên) {lean="none: thư viện này chưa phát biểu tổng trực tiếp"}
Mọi biểu diễn $A : V_1 \to V_2$ của $A_2$ có số chiều hữu hạn là tổng trực tiếp của các bản sao của ba biểu diễn không phân tích được:
$$
S_1 = (k \to 0), \qquad S_2 = (0 \to k), \qquad P_1 = (k \xrightarrow{1} k).
$$
Nếu $A$ có hạng $r$, thì có $r$ bản sao của $P_1$, $\dim V_1 - r$ bản sao của $S_1$ và $\dim V_2 - r$ bản sao của $S_2$.
:::

::: proof
Một đẳng cấu biểu diễn $(f_1, f_2)$ thay $A$ bởi $f_2 A f_1^{-1}$, tức là một phép đổi cơ sở trong mỗi không gian. Theo dạng chuẩn hạng của A1, có các cơ sở mà trong đó $A = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$. $r$ vectơ cơ sở đầu tiên của $V_1$, mỗi vectơ cùng với ảnh của nó, cho $r$ bản sao của $P_1$. Các vectơ cơ sở còn lại của $V_1$ đi tới $0$ và cho các bản sao của $S_1$. Các vectơ cơ sở còn lại của $V_2$ không được ánh xạ tới và cho các bản sao của $S_2$. Các biểu diễn $S_1$ và $S_2$ có tổng số chiều $1$, nên chúng không phân tích được. Một cách tách $P_1$ thành hai hạng tử khác không sẽ phải là $(k \to 0) \oplus (0 \to k)$, với ánh xạ $0$, nhưng ánh xạ của $P_1$ khác $0$.
:::

::: figure fig:lmod-quiver {fig=a6-lmod-quiver width=0.9}
Quiver $A_2$ và ba biểu diễn không phân tích được của nó $S_1 = (k \to 0)$, $P_1 = (k \to k)$ và $S_2 = (0 \to k)$. Bên dưới, ma trận $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} : k^3 \to k^2$ có hạng $2$, được tách thành $P_1 \oplus P_1 \oplus S_1$.
:::

Số bản sao chỉ phụ thuộc vào $r$ và các số chiều, nên phân tích này là duy nhất nếu không kể thứ tự; Chương 9 chứng minh tính duy nhất như vậy cho mọi môđun có độ dài hữu hạn.

Với quiver khuyên có vô hạn biểu diễn không phân tích được: trên một trường đóng đại số, chúng là các khối Jordan $J_n(\lambda)$, theo Chương 4. Với quiver Kronecker danh sách còn dài hơn nữa, và Kronecker đã tìm ra nó vào năm 1890 cho các cặp ma trận; @exr:lmod-kronecker xét vectơ số chiều $(1, 1)$. Năm 1972, Gabriel chứng minh rằng một quiver liên thông chỉ có hữu hạn biểu diễn không phân tích được khi và chỉ khi đồ thị nền của nó là một sơ đồ Dynkin kiểu A, D hoặc E [@gabriel1972].

## Đại số đường đi

Một đường đi trong $Q$ là một dãy mũi tên $a_1, \dots, a_m$ với $t(a_j) = s(a_{j+1})$, viết là $a_m \cdots a_2 a_1$ giống như hợp thành của các ánh xạ. Với mỗi đỉnh $i$ còn có một đường đi $e_i$ có độ dài $0$.

::: definition def:lmod-path-algebra (Đại số đường đi) {lean="none: Mathlib có các đường đi trong một quiver nhưng không có đại số đường đi, vành có các đường đi làm cơ sở và phép nối làm phép nhân"}
**Đại số đường đi** $kQ$ là không gian vectơ có cơ sở là các đường đi của $Q$. Tích của hai đường đi $q$ và $p$ là đường đi $qp$ (đi $p$ trước, rồi đến $q$) nếu $p$ kết thúc tại nơi $q$ bắt đầu, và bằng $0$ trong trường hợp ngược lại. Tổng $e_1 + \dots + e_n$ của các đường đi có độ dài $0$ là phần tử đơn vị.
:::

::: example ex:lmod-path-algebras (Ba đại số đường đi)
1. Với $A_2$, các đường đi là $e_1$, $e_2$ và $a$. Các tích là $e_i^2 = e_i$, $e_1e_2 = e_2e_1 = 0$, $ae_1 = e_2a = a$, và mọi tích khác bằng $0$. Gửi $e_1 \mapsto E_{11}$, $e_2 \mapsto E_{22}$ và $a \mapsto E_{21}$ cho một đẳng cấu từ $kA_2$ lên các ma trận tam giác dưới cỡ $2 \times 2$, một bản sao của $T_2(k)$.
2. Với quiver khuyên, các đường đi là $e, x, x^2, \dots$, và $kQ = k[x]$.
3. Với quiver có một đỉnh và hai khuyên $x$ và $y$, các đường đi là các từ theo $x$ và $y$, và $kQ$ là đại số tự do $k\langle x, y\rangle$. Các môđun trên nó là các không gian vectơ cùng hai ma trận không nhất thiết giao hoán. Các $k[x, y]$-môđun của @sec:lmod-concrete là các môđun trên thương của nó theo iđêan hai phía sinh bởi $xy - yx$.
:::

::: proposition prop:lmod-quiver-modules (Biểu diễn là môđun) {lean="none: chứng minh dựa vào đại số đường đi, mà Lean chưa có"}
Biểu diễn của $Q$ và $kQ$-môđun trái là cùng một dữ liệu. Với một biểu diễn $V$, ta gắn $M = \bigoplus_i V_i$, trong đó $e_i$ tác động như phép chiếu lên $V_i$ và một mũi tên $a$ tác động như $V_a$ trên $V_{s(a)}$ và như $0$ trên các $V_j$ khác. Với một môđun $M$, ta gắn các không gian $V_i = e_iM$, và cho $V_a$ là tác động của $a$ trên $e_{s(a)}M$. Các cấu xạ giữa các biểu diễn là các đồng cấu của $kQ$-môđun.
:::

::: proof
Các phần tử $e_i$ là các phần tử lũy đẳng với $e_ie_j = 0$ khi $i \neq j$ và có tổng bằng $1$, nên $M = \bigoplus e_iM$ với mọi môđun $M$, theo lập luận của @thm:lmod-summands-idempotents áp dụng $n$ lần. Vì $a = e_{t(a)}ae_{s(a)}$, mũi tên $a$ ánh xạ $e_{s(a)}M$ vào $e_{t(a)}M$ và triệt tiêu các $e_jM$ khác. Vậy một môđun cho một biểu diễn, và tác động của mỗi đường đi được xác định bởi tác động của các mũi tên, nên hai cách xây dựng là ngược nhau. Một ánh xạ tuyến tính $f : M \to N$ giao hoán với mọi $e_i$ khi và chỉ khi nó là một danh sách các ánh xạ $f_i : e_iM \to e_iN$, và nó giao hoán với một mũi tên $a$ khi và chỉ khi $f_{t(a)}V_a = W_af_{s(a)}$.
:::

Vậy nghiên cứu các môđun trên vành tam giác $T_2(k)$ chính là nghiên cứu các ma trận đơn lẻ giữa hai không gian, và @prop:lmod-two-vertex liệt kê mọi môđun có số chiều hữu hạn của nó. Biểu diễn của quiver cho ta nhiều vành mà môđun trên chúng có thể vẽ ra được, và chúng sẽ làm ví dụ trong suốt cuốn sách: môđun xạ ảnh ở Chương 3, độ dài ở Chương 9 và căn ở Chương 12.

::: check chk:lmod-quivers
1. Tách biểu diễn $\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix} : k^2 \to k^2$ của $A_2$ thành các biểu diễn không phân tích được.
2. Số chiều của $kQ$ với quiver $1 \to 2 \to 3$ là bao nhiêu?
3. Iđêan trái $kA_2 e_1$ là $kA_2$-môđun nào?
:::
