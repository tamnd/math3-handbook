---
title: "Các đường trong một phép chặt cụt"
source: content/F11-homotopy-type-theory/07-truncations-and-images/04-trnc-paths.md
source_hash: "1c7e28e6"
translator: agent
reviewed_by: ""
---

Các đường giữa hai điểm $\lvert x \rvert_{n+1}$ và $\lvert y \rvert_{n+1}$ của một phép chặt cụt là gì? Phép chặt cụt $\lVert A \rVert_{n+1}$ là một $(n+1)$-kiểu, nên các đường này tạo thành một $n$-kiểu. Mỗi đường $p : x = y$ trong $A$ cho một đường như thế, đó là $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)$. Mục này chứng minh rằng các đường trong $\lVert A \rVert_{n+1}$ chính là phép $n$-chặt cụt của các đường trong $A$. Chứng minh dùng các mã, như trong @sec:pths-codes, và các mã nhận giá trị trong kiểu của các $n$-kiểu ở @thm:ntyp-type-of-types.

## Định lý

::: theorem thm:trnc-paths (Các đường trong một phép chặt cụt) {lean="none: univalence is false in Lean, and the proof needs the type of n-types to be an (n+1)-type"}
Cho $n \ge -2$, $A : \mathcal{U}_i$ và $x, y : A$. Có một tương đương
$$ \bigl(\lvert x \rvert_{n+1} = \lvert y \rvert_{n+1}\bigr) \simeq \lVert x = y \rVert_n $$
mà nghịch đảo của nó đưa $\lvert p \rvert_n$ tới $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)$ với mỗi $p : x = y$. Với $n \ge -1$, điều này đúng theo phán đoán, và với $n = -2$, nó chỉ đúng sai khác một đường. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

::: proof
Trường hợp $n = -2$. Kiểu $\lVert A \rVert_{-1}$ là một mệnh đề, nên nó là một tập hợp theo @prop:ntyp-prop-characterization, và $\lvert x \rvert = \lvert y \rvert$ là một mệnh đề. Nó có một phần tử nhờ $\tau_A$, nên nó co rút được. Vế phải là $\lVert x = y \rVert_{-2} \equiv \mathbf{1}$. Một ánh xạ giữa hai kiểu co rút được là một tương đương, như trong chứng minh của @prop:trnc-universal. Nghịch đảo đưa $\lvert p \rvert_{-2} \equiv \star$ tới một đường, và đường này bằng $\mathrm{ap}_{\lvert \cdot \rvert}(p)$ vì $\lvert x \rvert = \lvert y \rvert$ co rút được.

Trường hợp $n \ge -1$. Đặt $T := \lVert A \rVert_{n+1}$, một $(n+1)$-kiểu nhờ $\tau^{n+1}_A$. Ta dựng các mã, rồi mã hóa và giải mã, rồi kiểm tra cả hai hợp thành.

1. Mã. Theo @thm:ntyp-type-of-types, vốn dùng tiên đề cho $\mathcal{U}_i$, kiểu $\mathcal{U}_i^{\le n}$ của các $n$-kiểu là một $(n+1)$-kiểu của $\mathcal{U}_{i+1}$. Theo phần 4 của @thm:ntyp-closure, vốn dùng tiên đề cho $\mathcal{U}_{i+1}$, $T \to \mathcal{U}_i^{\le n}$ cũng vậy. Với $x : A$, định nghĩa $\mathrm{Code}(\lvert x \rvert_{n+1}, -) : T \to \mathcal{U}_i^{\le n}$ bằng quy nạp cho họ hằng $\mathcal{U}_i^{\le n}$, với $\lvert y \rvert_{n+1} \mapsto (\lVert x = y \rVert_n, \tau^n)$. Khi đó quy nạp cho họ hằng $T \to \mathcal{U}_i^{\le n}$ cho
$$ \mathrm{Code} : T \to T \to \mathcal{U}_i^{\le n}, \qquad \mathrm{Code}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}) \equiv (\lVert x = y \rVert_n, \tau^n). $$
Viết $\mathrm{code}(u, v) := \mathrm{pr}_1(\mathrm{Code}(u, v))$. Mỗi $\mathrm{code}(u, v)$ là một $n$-kiểu, và $\mathrm{code}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}) \equiv \lVert x = y \rVert_n$.
2. Tính phản xạ. Mỗi $\mathrm{code}(u, u)$ là một $n$-kiểu, nên là một $(n+1)$-kiểu theo @prop:ntyp-cumulative. Quy nạp theo $u : T$ cho $r : \prod_{u : T} \mathrm{code}(u, u)$ với $r(\lvert x \rvert_{n+1}) \equiv \lvert \mathrm{refl}_x \rvert_n$.
3. Mã hóa. Với $u, v : T$ và $q : u = v$, đặt
$$ \mathrm{encode}(u, v, q) := \mathrm{transport}^{\mathrm{code}(u, -)}(q, r(u)) : \mathrm{code}(u, v). $$
4. Giải mã. Kiểu $u = v$ là một $n$-kiểu, vì $T$ là một $(n+1)$-kiểu. Vậy $\mathrm{code}(u, v) \to (u = v)$ là một $n$-kiểu theo phần 4 của @thm:ntyp-closure, và là một $(n+1)$-kiểu theo @prop:ntyp-cumulative. Quy nạp theo $u$ rồi theo $v$ đưa định nghĩa về các điểm. Ở đó, ta cần một ánh xạ $\lVert x = y \rVert_n \to (\lvert x \rvert_{n+1} = \lvert y \rvert_{n+1})$ đi vào một $n$-kiểu, và quy nạp cho họ hằng này cho ánh xạ đó với
$$ \mathrm{decode}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}, \lvert p \rvert_n) \equiv \mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p). $$
5. Mã hóa rồi giải mã. Cho $q : u = v$. Nhờ quy nạp đường có gốc theo $q$, với $v$ tự do, ta có thể lấy $v \equiv u$ và $q \equiv \mathrm{refl}_u$. Khi đó $\mathrm{encode}(u, u, \mathrm{refl}_u) \equiv r(u)$, và ta cần $\mathrm{decode}(u, u, r(u)) = \mathrm{refl}_u$ với mọi $u : T$. Đây là một đường trong $n$-kiểu $u = u$, nên kiểu của nó là một $(n-1)$-kiểu và là một $(n+1)$-kiểu. Quy nạp theo $u$ đưa khẳng định về $u \equiv \lvert x \rvert_{n+1}$. Ở đó, vế trái là $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(\mathrm{refl}_x) \equiv \mathrm{refl}$, và $\mathrm{refl}$ là đường cần tìm.
6. Giải mã rồi mã hóa. Ta cần $\mathrm{encode}(u, v, \mathrm{decode}(u, v, c)) = c$ với mọi $u, v : T$ và $c : \mathrm{code}(u, v)$. Đây là một đường trong một $n$-kiểu. Vậy kiểu $\prod_{c} (\ldots)$ là một $(n-1)$-kiểu theo phần 4 của @thm:ntyp-closure, và là một $(n+1)$-kiểu. Quy nạp theo $u$ và $v$ đưa khẳng định về $u \equiv \lvert x \rvert_{n+1}$ và $v \equiv \lvert y \rvert_{n+1}$. Khi đó $c : \lVert x = y \rVert_n$, và khẳng định cho $c$ là một đường trong một $n$-kiểu, nên nó là một $n$-kiểu. Quy nạp theo $c$ đưa nó về $c \equiv \lvert p \rvert_n$ với $p : x = y$. Ta cần
$$ \mathrm{encode}\bigl(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}, \mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)\bigr) = \lvert p \rvert_n. $$
Nhờ quy nạp đường có gốc theo $p$, với $y$ tự do, ta có thể lấy $p \equiv \mathrm{refl}_x$. Khi đó vế trái là $\mathrm{transport}(\mathrm{refl}, r(\lvert x \rvert_{n+1})) \equiv \lvert \mathrm{refl}_x \rvert_n$, và $\mathrm{refl}$ là đường cần tìm.

Các bước 5 và 6 làm cho $\mathrm{decode}(u, v)$ thành một nghịch đảo kèm hai đồng luân của $\mathrm{encode}(u, v)$. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có. Tại $u \equiv \lvert x \rvert_{n+1}$ và $v \equiv \lvert y \rvert_{n+1}$, đó chính là khẳng định, và bước 4 là phán đoán trên $\lvert p \rvert_n$.
:::

Trong bước 6, biến $y$ phải được giữ tự do. Đường $p$ đi từ $x$ tới $y$, và quy nạp đường có gốc cần điểm cuối $y$ là một biến. Đó là lý do các mã phụ thuộc vào hai điểm của $T$ chứ không phải một điểm.

Trường hợp $n = -1$ là phổ biến nhất. Hai điểm $\lvert x \rvert_0$ và $\lvert y \rvert_0$ của tập hợp $\lVert A \rVert_0$ bằng nhau khi và chỉ khi tồn tại thuần túy một đường $x = y$, theo nghĩa của @def:trnc-logic. Chẳng hạn, trong $\lVert \mathbf{2} \rVert_0$, kiểu $\lvert 0_{\mathbf{2}} \rvert_0 = \lvert 1_{\mathbf{2}} \rvert_0$ là $\lVert 0_{\mathbf{2}} = 1_{\mathbf{2}} \rVert_{-1}$. Một ánh xạ từ kiểu này vào mệnh đề $\mathbf{0}$ có được từ @prop:mltt-true-false và @cor:trnc-recursion, nên hai điểm khác nhau.

@fig:trnc-paths vẽ các mã với điểm thứ nhất $u := \lvert x \rvert_{n+1}$ cố định. Ở phía trên mỗi điểm $v$ của $T$ là $n$-kiểu $\mathrm{code}(u, v)$. Một đường $q : u = v$ chuyển điểm $r(u)$ dọc theo họ này tới $\mathrm{encode}(u, v, q)$.

::: figure fig:trnc-paths {fig=f11-trnc-paths width=0.8}
Các mã trên một phép chặt cụt. Đường nằm ngang ở đáy là $T = \lVert A \rVert_{n+1}$ với các điểm $u = \lvert x \rvert_{n+1}$ và $v = \lvert y \rvert_{n+1}$. Ở phía trên $v$ là $n$-kiểu $\mathrm{code}(u, v) = \lVert x = y \rVert_n$. Đường $q : u = v$ đưa $r(u) = \lvert \mathrm{refl}_x \rvert_n$ tới $\mathrm{encode}(u, v, q)$.
:::

## Các vòng trong một phép chặt cụt

Định lý có một dạng cho các không gian vòng lặp nhiều lần. Với một kiểu có điểm gốc $(X, x)$ và $n \ge -2$, ta xem $\lVert X \rVert_n$ có điểm gốc là $\lvert x \rvert_n$. Ở đây $k$ là một hằng số cố định, giống như bậc $n + k$. Theo @def:pths-loops, $\Omega^{k+1}(X, x) \equiv \Omega^k(\Omega(X, x))$. Mở định nghĩa này $k$ lần, ta được $\Omega^{k+1}(X, x) \equiv \Omega(\Omega^k(X, x))$. Vậy @cor:trnc-loops là một lược đồ theo $n$ và $k$. Ta cũng cần các không gian vòng của các tương đương.

Cho $(f, f_0) : (X, x) \to (Y, y)$ là một ánh xạ bảo toàn điểm gốc với $f$ là một tương đương. Khi đó $\Omega(f)$ là một tương đương. Thật vậy, $\mathrm{ap}_f$ là một tương đương theo @thm:eqvt-ap-equivalence. Các ánh xạ $q \mapsto f_0^{-1} \bullet q$ và $q \mapsto q \bullet f_0$ là các tương đương, có nghịch đảo là $q \mapsto f_0 \bullet q$ và $q \mapsto q \bullet f_0^{-1}$ theo @thm:idty-groupoid. Vậy hợp thành $\Omega(f)$ của chúng là một tương đương theo @prop:eqvt-two-of-three. Ngoài ra, $\Omega(f)(p \bullet q) = \Omega(f)(p) \bullet \Omega(f)(q)$, theo phần 1 của @prop:pths-ap-laws và phép giản ước $f_0 \bullet f_0^{-1} = \mathrm{refl}$.

::: corollary cor:trnc-loops (Các vòng trong một phép chặt cụt) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Cho $n \ge -2$, $k \ge 0$, $A : \mathcal{U}_i$ và $a : A$. Có một tương đương bảo toàn điểm gốc
$$ e_k : \Omega^k\bigl(\lVert A \rVert_{n+k}, \lvert a \rvert_{n+k}\bigr) \simeq \bigl\lVert \Omega^k(A, a) \bigr\rVert_n. $$
Với $k \ge 1$, nó tôn trọng phép nối: $e_k(p \bullet q) = e_k(p) \bullet e_k(q)$, trong đó $\lvert s \rvert_n \bullet \lvert t \rvert_n := \lvert s \bullet t \rvert_n$ ở vế phải. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

::: proof
Trước hết là phép nối ở vế phải. Cho $X$ là một kiểu với $x : X$, và đặt $L := \lVert x = x \rVert_n$, một $n$-kiểu. Với $n = -2$, nó là $\mathbf{1}$, và phép toán có giá trị duy nhất $\star$. Với $n \ge -1$, quy nạp cho họ hằng $L$, trước theo $s$ rồi theo $t$, cho $\lvert s \rvert_n \bullet \lvert t \rvert_n \equiv \lvert s \bullet t \rvert_n$.

Ta chứng minh khẳng định cho mọi $n \ge -2$, mọi kiểu $A$ và mọi $a : A$ cùng một lúc, bằng quy nạp theo $k$.

1. Trường hợp $k = 0$. Cả hai vế đều là $(\lVert A \rVert_n, \lvert a \rvert_n)$, và $e_0$ là ánh xạ đồng nhất.
2. Trường hợp $k + 1$. Giả thiết quy nạp ở bậc $n + 1$ cho một tương đương bảo toàn điểm gốc $e_k : \Omega^k(\lVert A \rVert_{n+1+k}) \simeq \lVert \Omega^k(A, a) \rVert_{n+1}$. Áp dụng $\Omega$ cho nó. Sau đó áp dụng @thm:trnc-paths cho kiểu $\Omega^k(A, a)$, tại điểm gốc $c$ của nó và ở bậc $n$:
$$ \Omega^{k+1}\bigl(\lVert A \rVert_{n+k+1}\bigr) \simeq \Omega\bigl(\lVert \Omega^k(A, a) \rVert_{n+1}, \lvert c \rvert_{n+1}\bigr) \simeq \bigl\lVert \Omega^{k+1}(A, a) \bigr\rVert_n. $$
Ánh xạ thứ nhất là $\Omega(e_k)$, một tương đương theo nhận xét ở trên. Nếu $n = -2$, kiểu cuối cùng là $\mathbf{1}$. Vậy hợp thành bảo toàn điểm gốc và tôn trọng phép nối, vì hai phần tử bất kỳ của $\mathbf{1}$ bằng nhau. Cho $n \ge -1$. Ánh xạ thứ hai là $\mathrm{encode}$. Nó bảo toàn điểm gốc, vì $\mathrm{encode}(\mathrm{refl}) \equiv r(\lvert c \rvert_{n+1}) \equiv \lvert \mathrm{refl}_c \rvert_n$ theo bước 3 trong chứng minh của @thm:trnc-paths. Vậy $e_{k+1}$, tức là hợp thành này, là một tương đương bảo toàn điểm gốc.

Với phép nối, cho $n \ge -1$. Ánh xạ $\Omega(e_k)$ tôn trọng phép nối theo nhận xét ở trên. Với $\mathrm{encode}$, chỉ cần chỉ ra rằng nghịch đảo $\mathrm{decode}$ của nó tôn trọng phép nối. Một đường $\mathrm{decode}(c_1 \bullet c_2) = \mathrm{decode}(c_1) \bullet \mathrm{decode}(c_2)$ nằm trong một kiểu đường của một $n$-kiểu, nên nằm trong một $n$-kiểu. Quy nạp theo $c_1$ và $c_2$ đưa khẳng định về $c_1 \equiv \lvert s \rvert_n$ và $c_2 \equiv \lvert t \rvert_n$. Khi đó vế trái là $\mathrm{ap}_{\lvert \cdot \rvert}(s \bullet t)$, và phần 1 của @prop:pths-ap-laws cho đường cần có. Áp dụng $\mathrm{encode}$ cho cả hai vế của đường này, và dùng các đồng luân của các bước 5 và 6.
:::

Chương 8 dùng hệ quả này cho các nhóm đồng luân. Ở đó $\pi_k(A, a)$ là tập hợp $\lVert \Omega^k(A, a) \rVert_0$, và $e_k$ tại $n = 0$ cho $\pi_k(A, a) \simeq \Omega^k(\lVert A \rVert_k, \lvert a \rvert_k)$ với $k \ge 1$, tương thích với phép nối. Chương 8 cũng cần việc chặt cụt ở bậc cao hơn $k$ không làm thay đổi $\pi_k$. Để làm điều này, ta so sánh hai phép chặt cụt.

::: lemma lem:trnc-twice (Chặt cụt hai lần) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $-2 \le n \le m$ và $A : \mathcal{U}_i$. Có một tương đương $\lVert \lVert A \rVert_m \rVert_n \simeq \lVert A \rVert_n$ đưa $\lvert \lvert a \rvert_m \rvert_n$ tới $\lvert a \rvert_n$. Chứng minh không dùng tiên đề nào.
:::

::: proof
Với $n = -2$, cả hai vế đều là $\mathbf{1}$. Cho $n \ge -1$. Một $n$-kiểu là một $m$-kiểu, theo @prop:ntyp-cumulative áp dụng $m - n$ lần. Vậy $\lVert A \rVert_n$ là một $m$-kiểu, và quy nạp trên $\lVert A \rVert_m$ vào kiểu này cho một ánh xạ với $\lvert a \rvert_m \mapsto \lvert a \rvert_n$. Quy nạp trên phép chặt cụt ngoài cho $\alpha : \lVert \lVert A \rVert_m \rVert_n \to \lVert A \rVert_n$. Theo chiều ngược lại, $\beta := \lVert \lvert \cdot \rvert_m \rVert_n$ đưa $\lvert a \rvert_n$ tới $\lvert \lvert a \rvert_m \rvert_n$. Cả hai hợp thành đều đồng luân với ánh xạ đồng nhất nhờ quy nạp vào các đường. Với $\beta \circ \alpha$, việc này cần hai phép quy nạp, trong đó phép bên trong là quy nạp trên $\lVert A \rVert_m$ vào các đường của một $n$-kiểu, vốn là các $m$-kiểu. Tại các điểm, hai vế trùng nhau theo phán đoán. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có.
:::

::: corollary cor:trnc-homotopy-groups (Phép chặt cụt giữ các nhóm đồng luân thấp) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Cho $0 \le k \le n$, $A : \mathcal{U}_i$ và $a : A$. Khi đó
$$ \bigl\lVert \Omega^k(\lVert A \rVert_n, \lvert a \rvert_n) \bigr\rVert_0 \simeq \bigl\lVert \Omega^k(A, a) \bigr\rVert_0. $$
Với $k \ge 1$, tương đương này tôn trọng phép nối, với $\lvert s \rvert_0 \bullet \lvert t \rvert_0 := \lvert s \bullet t \rvert_0$ ở cả hai vế. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

::: proof
Đặt $m := n - k \ge 0$. Khi đó @cor:trnc-loops ở bậc $m$ cho $\Omega^k(\lVert A \rVert_n) \simeq \lVert \Omega^k(A, a) \rVert_m$. Phần 3 của @lem:trnc-functor cho $\lVert \Omega^k(\lVert A \rVert_n) \rVert_0 \simeq \lVert \lVert \Omega^k(A, a) \rVert_m \rVert_0$, và @lem:trnc-twice với $0 \le m$ bỏ đi phép chặt cụt bên trong.

Cho $k \ge 1$. Kiểu ở giữa có phép toán với $\lvert c \rvert_0 \bullet \lvert c' \rvert_0 \equiv \lvert c \bullet c' \rvert_0$, trong đó $c \bullet c'$ là phép toán của @cor:trnc-loops trên $\lVert \Omega^k(A, a) \rVert_m$. Hệ quả đó cho một đường $e_k(p \bullet q) = e_k(p) \bullet e_k(q)$. Vậy $\lVert e_k \rVert_0$ tôn trọng phép nối tại các điểm $\lvert p \rvert_0$ và $\lvert q \rvert_0$, theo quy tắc tính của nó. Nó tôn trọng phép nối ở mọi nơi, nhờ quy nạp vào các đường của một tập hợp. Ánh xạ của @lem:trnc-twice đưa $\lvert \lvert s \rvert_m \rvert_0$ tới $\lvert s \rvert_0$, và $\lvert s \rvert_m \bullet \lvert t \rvert_m \equiv \lvert s \bullet t \rvert_m$. Vậy nó tôn trọng phép nối tại các điểm. Các kiểu đường của một tập hợp là các mệnh đề, nên chúng là các $m$-kiểu và các $0$-kiểu. Quy nạp ở bậc $0$ rồi ở bậc $m$ cho khẳng định ở mọi nơi.
:::

::: check chk:trnc-paths

1. @thm:trnc-paths nói gì với $n = -1$ và kiểu $\mathbb{N}$, tại các điểm $\lvert 2 \rvert_0$ và $\lvert 3 \rvert_0$?
2. Trong bước 1 của chứng minh, vì sao các mã phải nhận giá trị trong $\mathcal{U}_i^{\le n}$ chứ không phải trong $\mathcal{U}_i$?
3. @cor:trnc-loops nói gì với $k = 1$ và $n = -1$?
:::
