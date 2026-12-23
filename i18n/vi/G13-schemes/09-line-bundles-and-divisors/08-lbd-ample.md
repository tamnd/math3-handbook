---
title: "Các phân thớ đường dồi dào"
source: content/G13-schemes/09-line-bundles-and-divisors/08-lbd-ample.md
source_hash: "ec7a4c5b"
translator: agent
reviewed_by: ""
---

## Đủ lát cắt sau khi lấy lũy thừa

Các lát cắt của $\mathcal{O}(1)$ tách các điểm của $\mathbb{P}^n$, và mỗi bó mạch lạc có đủ lát cắt sau một phép xoắn (@thm:qcoh-serre). Mỗi tính chất trong hai tính chất này có thể dùng làm định nghĩa cho một $\mathcal{L}$ tùy ý. Định lý chính của mục này nói rằng chúng khớp với nhau, sai khác một lũy thừa của $\mathcal{L}$.

::: definition def:lbd-ample (Rất dồi dào và dồi dào) {lean="none: Mathlib không có các bó phong phú"}
1. Cho $X$ là một lược đồ trên một vành $A$. Một bó khả nghịch $\mathcal{L}$ trên $X$ là một **bó khả nghịch rất dồi dào** đối với $A$ nếu có một $N \geq 0$ và một phép nhúng $i : X \to \mathbb{P}^N_A$ trên $A$ với $\mathcal{L} \cong i^\ast\mathcal{O}(1)$.
2. Cho $X$ là một lược đồ Noether và $\mathcal{L}$ là một bó khả nghịch trên $X$. Bó này là **bó khả nghịch dồi dào** nếu với mỗi bó mạch lạc $\mathcal{F}$ trên $X$, có $n_0$ sao cho $\mathcal{F} \otimes \mathcal{L}^n$ sinh bởi các lát cắt toàn cục với mọi $n \geq n_0$.
:::

Đây là các định nghĩa của Hartshorne. Grothendieck cho phép nhúng đi vào phân thớ $\mathbb{P}(\mathcal{E})$ của một bó tựa mạch lạc $\mathcal{E}$. Với một $X$ tựa compact và tách, ông gọi $\mathcal{L}$ là dồi dào nếu các tập afin trong số các $X_s$ với $s \in \Gamma(X, \mathcal{L}^n)$, $n \geq 1$, phủ $X$ [@grothendieck1961a]. Stacks Project cũng dùng định nghĩa sau, cho $X$ tựa compact. Trên một lược đồ Noether, dạng này của “dồi dào” tương đương với dạng của ta, và Bước 1 của chứng minh dưới đây là một nửa của điều đó.

Khái niệm “rất dồi dào” phụ thuộc vào $A$, còn “dồi dào” thì không. Với bó $\mathcal{O}$ trên một lược đồ Noether afin, mỗi bó mạch lạc đều sinh bởi các lát cắt toàn cục, nên $\mathcal{O}$ là dồi dào ở đó. Điều tương tự đúng trên một lược đồ con mở $W$ của một lược đồ như vậy, ví dụ trên mặt phẳng bỏ đi gốc tọa độ. Một bó mạch lạc trên $W$ mở rộng thành một bó mạch lạc theo @prop:qcoh-extend-coherent, và các lát cắt của bó này thu hẹp được.

::: lemma lem:lbd-ample-rules (Lũy thừa và lược đồ con đóng) {lean="none: phát biểu dùng các bó phong phú, mà Mathlib không có"}
Cho $X$ là Noether và $\mathcal{L}$ là một bó khả nghịch trên $X$.

1. Với $m \geq 1$, bó $\mathcal{L}$ là dồi dào khi và chỉ khi $\mathcal{L}^m$ là dồi dào.
2. Nếu $\mathcal{L}$ là dồi dào và $j : Z \to X$ là một lược đồ con đóng thì $j^\ast\mathcal{L}$ là dồi dào.
:::

::: proof
1. Nếu $\mathcal{L}$ là dồi dào thì $\mathcal{L}^m$ cũng vậy theo định nghĩa. Cho $\mathcal{L}^m$ là dồi dào và $\mathcal{F}$ là mạch lạc. Áp dụng định nghĩa đối với $\mathcal{L}^m$ cho $m$ bó $\mathcal{F} \otimes \mathcal{L}^r$ với $0 \leq r < m$, và lấy giá trị lớn nhất của $m$ cận. Mỗi $n$ đều có dạng $qm + r$.
2. Cho $\mathcal{G}$ là mạch lạc trên $Z$. Khi đó $j_\ast\mathcal{G}$ là mạch lạc. Nếu $j_\ast\mathcal{G} \otimes \mathcal{L}^n$ sinh bởi các lát cắt toàn cục thì kéo lùi $\mathcal{G} \otimes (j^\ast\mathcal{L})^n$ của nó cũng vậy, vì $j^\ast j_\ast\mathcal{G} = \mathcal{G}$.
:::

::: theorem thm:lbd-ample (Dồi dào nghĩa là có một lũy thừa rất dồi dào) {lean="none: phát biểu dùng các bó phong phú, mà Mathlib không có"}
Cho $A$ là một vành Noether, $X$ là một lược đồ kiểu hữu hạn trên $A$, và $\mathcal{L}$ là một bó khả nghịch trên $X$. Khi đó $\mathcal{L}$ là dồi dào khi và chỉ khi $\mathcal{L}^m$ là rất dồi dào đối với $A$ với một $m \geq 1$ nào đó.
:::

::: proof
Lược đồ $X$ là Noether (@prop:mph-finite-type-permanence).

*Nếu $\mathcal{L}^m$ là rất dồi dào.* Theo bổ đề, ta có thể lấy $m = 1$. Vậy $\mathcal{L} = i^\ast\mathcal{O}(1)$ với một phép nhúng đóng $i : X \to W$ vào một lược đồ con mở $W$ của $P = \mathbb{P}^N_A$. Cho $\mathcal{F}$ là mạch lạc trên $X$. Bó $i_\ast\mathcal{F}$ là mạch lạc trên $W$. Theo @prop:qcoh-extend-coherent, có một bó mạch lạc $\mathcal{G}$ trên $P$ với $\mathcal{G}|_W \cong i_\ast\mathcal{F}$. Theo @thm:qcoh-serre cho chính $P$, bó $\mathcal{G}(n)$ sinh bởi các lát cắt toàn cục với mọi $n$ đủ lớn. Khi đó kéo lùi của nó lên $X$ cũng vậy, và kéo lùi này là $i^\ast i_\ast\mathcal{F} \otimes \mathcal{L}^n = \mathcal{F} \otimes \mathcal{L}^n$.

*Nếu $\mathcal{L}$ là dồi dào. Bước 1: mỗi $x \in X$ có một $n \geq 1$ và một $s \in \Gamma(X, \mathcal{L}^n)$ với $X_s$ afin và chứa $x$.* Cho $U$ là một lân cận mở afin của $x$ mà trên đó $\mathcal{L}$ có một cơ sở $e$. Cho $\mathcal{I}$ là bó iđêan của một lược đồ con đóng có tập điểm $X \setminus U$. Bó này mạch lạc. Vậy $\mathcal{I} \otimes \mathcal{L}^n$ sinh bởi các lát cắt toàn cục với một $n \geq 1$ nào đó. Thớ của nó tại $x$ là $\mathcal{L}^n_x$, nên nó có một lát cắt toàn cục $s$ sinh ra $\mathcal{L}^n_x$. Xem như một lát cắt của $\mathcal{L}^n$, nó thỏa mãn $x \in X_s$. Tại một điểm $y \notin U$, ta có $\mathcal{I}_y \subseteq \mathfrak{m}_y$, nên $s$ không sinh ra $\mathcal{L}^n_y$. Do đó $X_s \subseteq U$. Với $s|_U = ae^n$, ta được $X_s = D(a)$, là một tập afin.

*Bước 2: một phép nhúng.* Không gian $X$ là tựa compact. Vậy hữu hạn tập $X_{s_1}, \dots, X_{s_r}$ như thế phủ nó. Thay các $s_i$ bằng các lũy thừa của chúng, điều này không làm thay đổi các tập $X_{s_i}$. Khi đó mọi $s_i$ đều là lát cắt của cùng một $\mathcal{L}^n$. Vành $B_i = \Gamma(X_{s_i}, \mathcal{O}_X)$ được sinh trên $A$ bởi hữu hạn phần tử $b_{ij}$. Theo @lem:qcoh-extend, có một $e \geq 1$ sao cho mỗi $b_{ij}s_i^e$ là thu hẹp của một lát cắt $t_{ij} \in \Gamma(X, \mathcal{L}^{ne})$. Ta dùng được một $e$ cho mọi $i$ và $j$, vì một $e$ lớn hơn cũng dùng được. Các lát cắt $s_i^e$ sinh ra $\mathcal{L}^{ne}$, nên các $s_i^e$ cùng với các $t_{ij}$ cho một cấu xạ $\varphi : X \to \mathbb{P}^N_A$ (@thm:lbd-maps). Gọi $V_i \subseteq \mathbb{P}^N_A$ là tập afin chuẩn của tọa độ ứng với $s_i^e$. Khi đó $\varphi^{-1}(V_i) = X_{s_i}$. Đồng cấu vành $\mathcal{O}(V_i) \to B_i$ có các giá trị $t_{ij}/s_i^e = b_{ij}$, nên nó là toàn ánh. Vì thế $X_{s_i} \to V_i$ là một phép nhúng đóng với mỗi $i$, và $\varphi$ là một phép nhúng đóng vào tập mở $V_1 \cup \dots \cup V_r$. Vậy $\varphi$ là một phép nhúng với $\varphi^\ast\mathcal{O}(1) \cong \mathcal{L}^{ne}$.
:::

Trong Bước 2, ảnh có thể bỏ sót một phần của $\mathbb{P}^N_A$ bên ngoài các $V_i$. Vậy nói chung phép nhúng này không đóng. Nếu $X$ là riêng trên $A$ và có một bó dồi dào thì $X$ là tựa xạ ảnh và riêng. Vậy nó là xạ ảnh trên $A$ (@prop:prj-quasi-proper).

## Những phân thớ đường nào là dồi dào

::: example ex:lbd-ample-pn (Không gian xạ ảnh và mặt bậc hai)
Cho $k$ là một trường và $n \geq 1$. Bó $\mathcal{O}(d)$ trên $\mathbb{P}^n_k$ là dồi dào khi và chỉ khi $d > 0$. Với $d > 0$, điều này suy ra từ định lý, vì $\mathcal{O}(1)$ là rất dồi dào, và từ bổ đề. Với $d \leq 0$, không bó $\mathcal{O}(-1) \otimes \mathcal{O}(d)^m$ nào với $m \geq 0$ sinh bởi các lát cắt toàn cục.

Trên $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ với các phép chiếu $p$ và $q$, đặt $\mathcal{O}(a, b) = p^\ast\mathcal{O}(a) \otimes q^\ast\mathcal{O}(b)$. Bó $\mathcal{O}(1, 1)$ là kéo lùi của $\mathcal{O}(1)$ qua phép nhúng Segre (@prop:prj-segre). Vậy nó rất dồi dào. Bó $\mathcal{O}(1, 0) = p^\ast\mathcal{O}(1)$ sinh bởi các lát cắt toàn cục và cho cấu xạ $p$. Nó không dồi dào: thu hẹp của nó lên một thớ $\{x\} \times \mathbb{P}^1_k$ của $p$ trên một điểm hữu tỉ là $\mathcal{O}$, vốn không dồi dào trên $\mathbb{P}^1_k$. Trong @exr:lbd-ample-quadric, bạn tìm mọi $\mathcal{O}(a, b)$ dồi dào, như trong @fig:lbd-ample.
:::

::: figure fig:lbd-ample {fig=g13-lbd-ample width=0.8}
Các bó $\mathcal{O}(a, b)$ trên $\mathbb{P}^1 \times \mathbb{P}^1$ như các điểm $(a, b)$ của một dàn. Các bó dồi dào có $a, b > 0$, và chúng lập thành góc phần tư mở. Các bó khác sinh bởi các lát cắt toàn cục nằm trên biên của nó. Các bó còn lại không sinh bởi các lát cắt toàn cục. Ba bó được đánh dấu là các bó của ví dụ, trong đó $\mathcal{O}(1, 0)$ cho phép chiếu $p$ và $\mathcal{O}(0, 1)$ cho $q$.
:::

::: example ex:lbd-ample-elliptic (Dồi dào, nhưng không rất dồi dào)
Cho $k$ là một trường với $\operatorname{char} k \neq 2$, và cho $E \subset \mathbb{P}^2_k$ là đường bậc ba $y^2z = x^3 - xz^2$ với điểm $Q = (0 : 1 : 0)$. Đa thức $x^3 - x$ không có nhân tử bội. Vậy phần $z \neq 0$ của $E$ là nguyên và chuẩn tắc (@exr:mph-normal-double-cover). Gần $Q$, đặt $y = 1$. Khi đó $z(1 + xz) = x^3$, nên $x$ sinh ra iđêan tối đại tại $Q$ và $v_Q(z) = 3$. Do đó $E$ là nguyên và chuẩn tắc. Đường thẳng $z = 0$ chỉ cắt $E$ tại $Q$. Vậy $\mathcal{O}(1)|_E \cong \mathcal{O}_E(3Q)$, và $\mathcal{O}_E(Q)$ là dồi dào.

Bó này không sinh bởi các lát cắt toàn cục. Một lát cắt là một hàm $g$ chính quy bên ngoài $Q$ với $v_Q(g) \geq -1$. Vậy $g = a(x) + b(x)y$ với các đa thức $a$ và $b$, trong đó bây giờ $x$ và $y$ là các tọa độ khi $z = 1$. Chúng có các cấp $-2$ và $-3$ tại $Q$. Cấp của $a(x)$ là chẵn và cấp của $b(x)y$ là lẻ, nên chúng không triệt tiêu nhau. Cấp $-1$ không xuất hiện. Do đó $g$ là hằng số, và $Q$ là một điểm cơ sở của $\mathcal{O}_E(Q)$. Nói riêng, $\mathcal{O}_E(Q)$ không rất dồi dào.
:::

::: check chk:lbd-ample
1. Cho $X$ là một lược đồ kiểu hữu hạn trên một trường. Chứng tỏ rằng $\mathcal{O}_X$ là dồi dào nếu $X$ là afin. Khi đó $\mathcal{O}_X$ có rất dồi dào đối với $k$ hay không?
2. Cho $\mathcal{L}$ là dồi dào và $\mathcal{M}$ là khả nghịch trên một lược đồ Noether. Chứng tỏ rằng $\mathcal{L}^n \otimes \mathcal{M}$ sinh bởi các lát cắt toàn cục với mọi $n$ đủ lớn, và suy ra $\mathcal{M}$ là một thương của hai bó khả nghịch sinh bởi các lát cắt toàn cục.
3. Trong chứng minh của định lý, giả thiết $X$ là kiểu hữu hạn trên $A$ được dùng ở đâu?
4. Với những $d$ nào thì $\mathcal{O}(d)$ trên $\mathbb{P}^0_k$ là dồi dào?
:::
