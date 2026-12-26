---
title: Làm mịn
source: content/A3-groups/09-composition-series/03-jh-refinement.md
source_hash: "616a86ea"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:jh-jordan-holder dùng quy nạp theo $|G|$, nên nó cần một nhóm hữu hạn. Otto Schreier đã tìm ra một chứng minh so sánh hai dãy á chuẩn tắc bất kỳ, không chỉ các dãy hợp thành, và đúng trong mọi nhóm. Nó chen thêm các số hạng vào cả hai dãy cho tới khi chúng có cùng các nhân tử.

::: definition def:jh-refinement (Làm mịn)
Một **làm mịn** của một dãy á chuẩn tắc là một dãy á chuẩn tắc chứa mọi số hạng của dãy thứ nhất, theo cùng thứ tự, và có thể có thêm các số hạng nằm giữa chúng.
:::

::: lean def:jh-refinement
:::

Dãy $\mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \{0\}$ là một làm mịn của $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$. Một làm mịn có thể lặp lại một số hạng, và khi đó nó có một nhân tử tầm thường. Mọi dãy đều là một làm mịn của chính nó.

## Bổ đề Zassenhaus

Công cụ để so sánh hai dãy là một bổ đề về bốn nhóm con. Với các nhóm con $H$ và $N$ của một nhóm, trong đó $N$ chuẩn tắc, $HN = \{hn : h \in H, n \in N\}$ là một nhóm con (@thm:hom-second-isomorphism). Trong bổ đề, $A^*$ chuẩn tắc trong $A$, và $A \cap B$ và $A \cap B^*$ là các nhóm con của $A$. Vậy $A^*(A \cap B)$ và $A^*(A \cap B^*)$ là các nhóm con của $A$, và tương tự $B^*(A \cap B)$ và $B^*(A^* \cap B)$ là các nhóm con của $B$.

::: lemma lem:jh-zassenhaus (Bổ đề Zassenhaus)
Cho $A$ và $B$ là các nhóm con của một nhóm $G$, cho $A^*$ là một nhóm con chuẩn tắc của $A$ và $B^*$ là một nhóm con chuẩn tắc của $B$. Khi đó $A^*(A \cap B^*)$ chuẩn tắc trong $A^*(A \cap B)$, $B^*(A^* \cap B)$ chuẩn tắc trong $B^*(A \cap B)$, và
$$ \frac{A^*(A \cap B)}{A^*(A \cap B^*)} \cong \frac{B^*(A \cap B)}{B^*(A^* \cap B)} . $$
:::

::: proof
Đặt $C = A \cap B$ và $D = (A^* \cap B)(A \cap B^*)$. Với $c \in C$ và $x \in A \cap B^*$ ta có $c x c^{-1} \in A$, và $c x c^{-1} \in B^*$ vì $B^*$ chuẩn tắc trong $B$. Vậy $A \cap B^*$ chuẩn tắc trong $C$. Tương tự, $A^* \cap B$ chuẩn tắc trong $C$, nên $D$ là một nhóm con của $C$, và nó chuẩn tắc trong $C$ vì là tích của hai nhóm con chuẩn tắc.

Định nghĩa $f : A^* C \to C/D$ bởi $f(ac) = cD$ với $a \in A^*$ và $c \in C$. Nếu $ac = a'c'$, thì $a'^{-1} a = c' c^{-1}$ nằm trong $A^* \cap C = A^* \cap B$, là một phần của $D$. Vậy $c'D = cD$, và $f$ được định nghĩa tốt. Với hai phần tử $ac$ và $a'c'$,
$$ (ac)(a'c') = \bigl(a \cdot c a' c^{-1}\bigr) \cdot c c' , $$
và $c a' c^{-1} \in A^*$ vì $c \in A$ và $A^*$ chuẩn tắc trong $A$. Vậy $f((ac)(a'c')) = cc'D = f(ac) f(a'c')$, và $f$ là một đồng cấu lên $C/D$.

Hạt nhân của $f$ là tập các $ac$ với $c \in D$. Viết một $c$ như thế thành $c = uv$ với $u \in A^* \cap B$ và $v \in A \cap B^*$. Khi đó $ac = (au)v$ nằm trong $A^*(A \cap B^*)$. Ngược lại, một phần tử $av$ với $a \in A^*$ và $v \in A \cap B^*$ có $f(av) = vD = D$, vì $v \in D$. Vậy hạt nhân là $A^*(A \cap B^*)$, do đó nó chuẩn tắc trong $A^*C$, và định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism) cho
$$ A^*(A \cap B) / A^*(A \cap B^*) \cong (A \cap B)/D . $$
Nhóm con $D$ không thay đổi khi ta đổi chỗ $A$ với $B$ và $A^*$ với $B^*$. Vậy cùng lập luận đó cho $B^*(A \cap B)/B^*(A^* \cap B) \cong (A \cap B)/D$, và hai nhóm thương đẳng cấu với nhau.
:::

Hình vẽ của @fig:jh-butterfly cho bổ đề cái tên thứ hai của nó, bổ đề con bướm. Chứng minh cho thấy hai cánh đẳng cấu với thân $(A \cap B)/D$.

::: figure fig:jh-butterfly {fig=a3-jh-butterfly width=0.75}
Các nhóm con của bổ đề Zassenhaus, mỗi nhóm được nối bằng một đoạn thẳng với các nhóm con lớn hơn kề nó, với $D = (A^* \cap B)(A \cap B^*)$. Ba đoạn thẳng đậm là cánh trái, thân và cánh phải của con bướm. Ba nhóm thương của chúng đẳng cấu với nhau.
:::

## Định lý Schreier

::: theorem thm:jh-schreier (Định lý làm mịn Schreier)
Hai dãy á chuẩn tắc bất kỳ của một nhóm đều có các làm mịn tương đương.
:::

::: proof
Cho $G = H_0 \supseteq \dots \supseteq H_m = \{e\}$ và $G = K_0 \supseteq \dots \supseteq K_n = \{e\}$ là các dãy á chuẩn tắc. Với $0 \leq i < m$ và $0 \leq j \leq n$, và với $0 \leq j < n$ và $0 \leq i \leq m$, đặt
$$ H_{i,j} = H_{i+1} (H_i \cap K_j), \qquad K_{j,i} = K_{j+1} (K_j \cap H_i) . $$
Khi đó $H_{i,0} = H_{i+1} H_i = H_i$ và $H_{i,n} = H_{i+1}$, và các $H_{i,j}$ giảm dần khi $j$ tăng. Áp dụng @lem:jh-zassenhaus với $A = H_i$, $A^* = H_{i+1}$, $B = K_j$ và $B^* = K_{j+1}$. Bổ đề nói rằng $H_{i,j+1}$ chuẩn tắc trong $H_{i,j}$, rằng $K_{j,i+1}$ chuẩn tắc trong $K_{j,i}$, và rằng
$$ H_{i,j} / H_{i,j+1} \cong K_{j,i} / K_{j,i+1} . $$ {#eq:jh-schreier-match}
Vậy chuỗi
$$ G = H_{0,0} \supseteq H_{0,1} \supseteq \dots \supseteq H_{0,n} = H_{1,0} \supseteq H_{1,1} \supseteq \dots \supseteq H_{m-1,n} = \{e\} $$
là một làm mịn của dãy thứ nhất, có độ dài $mn$. Tương tự, các $K_{j,i}$ cho một làm mịn của dãy thứ hai, có độ dài $nm$. Theo @eq:jh-schreier-match, nhân tử của làm mịn thứ nhất ở vị trí $(i, j)$ đẳng cấu với nhân tử của làm mịn thứ hai ở vị trí $(j, i)$. Vậy hai làm mịn là tương đương.
:::

::: example ex:jh-schreier-z60 (Hai dãy của $\mathbb{Z}/60$)
Lấy các dãy có cấp $60, 10, 1$ và $60, 15, 3, 1$ của @fig:jh-refinement-grid. Trong $\mathbb{Z}/60$, tổng của các nhóm con cấp $a$ và $b$ có cấp $\operatorname{lcm}(a, b)$, và giao của chúng có cấp $\gcd(a, b)$. Đọc cấp của các số hạng $H_{i,j}$ theo từng hàng cho làm mịn
$$ 60, \ 30, \ 30, \ 10, \ 5, \ 1, \ 1 $$
của dãy thứ nhất, với các nhân tử $\mathbb{Z}/2, \{0\}, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/5, \{0\}$. Các số hạng $K_{j,i}$ có cấp $60, 30, 15, 15, 3, 1, 1$, với các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \{0\}, \mathbb{Z}/5, \mathbb{Z}/3, \{0\}$. Đây là cùng sáu nhân tử, được ghép với nhau theo từng ô trong lưới.
:::

::: figure fig:jh-refinement-grid {fig=a3-jh-refinement-grid width=0.9}
Cách dựng của Schreier cho các dãy $\mathbb{Z}/60 \supseteq \langle 6 \rangle \supseteq \{0\}$ và $\mathbb{Z}/60 \supseteq \langle 4 \rangle \supseteq \langle 20 \rangle \supseteq \{0\}$. Các hàng là các bước của dãy thứ nhất, các cột là các bước của dãy thứ hai. Ô ở hàng $i$ và cột $j$ chứa nhân tử $H_{i,j}/H_{i,j+1}$, đẳng cấu với $K_{j,i}/K_{j,i+1}$. Các ô nhạt màu là các nhân tử tầm thường.
:::

## Jordan-Hölder cho mọi nhóm

::: corollary cor:jh-any-group (Jordan-Hölder cho nhóm bất kỳ)
Nếu một nhóm $G$ có một dãy hợp thành, thì hai dãy hợp thành bất kỳ của $G$ đều tương đương.
:::

::: proof
Cho $G_i$ là các số hạng của một dãy hợp thành, và lấy một làm mịn của nó. Số hạng $M$ đứng ngay sau $G_i$ trong làm mịn chuẩn tắc trong $G_i$ và chứa $G_{i+1}$. Theo @lem:jh-maximal-simple, nó là $G_i$ hoặc $G_{i+1}$. Tiếp tục dọc theo làm mịn, ta thấy rằng mọi số hạng mới đều bằng một $G_i$ nào đó. Vậy các nhân tử không tầm thường của làm mịn là các nhân tử của dãy hợp thành, và các nhân tử còn lại là tầm thường. Theo @thm:jh-schreier, hai dãy hợp thành của $G$ có các làm mịn tương đương. Trong phép ghép cặp, một nhân tử tầm thường đi tới một nhân tử tầm thường. Bỏ các nhân tử tầm thường ở cả hai phía; phần còn lại ghép cặp các nhân tử của hai dãy hợp thành.
:::

Một số nhóm không có dãy hợp thành nào cả.

::: proposition prop:jh-z-no-series (Các số nguyên)
Nhóm $\mathbb{Z}$ không có dãy hợp thành.
:::

::: proof
Giả sử $\mathbb{Z} = G_0 \supseteq \dots \supseteq G_n = \{0\}$ là một dãy hợp thành. Khi đó $n \geq 1$ vì $\mathbb{Z} \neq \{0\}$, và nhân tử cuối $G_{n-1}/\{0\} \cong G_{n-1}$ là đơn. Theo @thm:cos-subgroups-of-z, $G_{n-1} = m\mathbb{Z}$ với một $m \geq 1$ nào đó, và $2m\mathbb{Z}$ là một nhóm con chuẩn tắc của $m\mathbb{Z}$ khác $\{0\}$ và $m\mathbb{Z}$. Vậy $G_{n-1}$ không đơn, mâu thuẫn.
:::

Nhóm $\mathbb{Z}$ có nhiều dãy á chuẩn tắc, chẳng hạn $\mathbb{Z} \supseteq 4\mathbb{Z} \supseteq \{0\}$, với các nhân tử $\mathbb{Z}/4$ và $4\mathbb{Z} \cong \mathbb{Z}$. Mọi làm mịn của nó vẫn kết thúc bằng một bước $m\mathbb{Z} \supseteq \{0\}$ có nhân tử vô hạn.

::: check chk:jh-refinement
1. Thực hiện cách dựng của Schreier cho $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$ và $\mathbb{Z}/12 \supseteq \langle 6 \rangle \supseteq \{0\}$, và ghép cặp các nhân tử.
2. Chứng minh rằng $\mathbb{Q}$ với phép cộng không có dãy hợp thành.
3. Lấy $A^* = \{e\}$, $B = G$ và $B^* = N$, một nhóm con chuẩn tắc của $G$, trong @lem:jh-zassenhaus. Chứng minh rằng bổ đề cho định lý đẳng cấu thứ hai.
:::
