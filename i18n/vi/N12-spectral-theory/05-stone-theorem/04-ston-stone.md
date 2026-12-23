---
title: "Định lý Stone"
source: content/N12-spectral-theory/05-stone-theorem/04-ston-stone.md
source_hash: "e9ecf488"
translator: agent
reviewed_by: ""
---

@prop:ston-exp dựng một nhóm unita liên tục mạnh từ mọi toán tử tự liên hợp. Chiều đảo là nửa thứ hai của cột mốc của cuốn sách này, sau định lý phổ của Chương 4: mọi nhóm như vậy đến từ một toán tử tự liên hợp, như các phép tịnh tiến đến từ động lượng và sự tiến hóa theo thời gian đến từ năng lượng.

Phép chứng minh tìm giải thức của toán tử sinh dưới dạng một phép biến đổi Laplace. Với $\lambda$ thực,
$$ \int_0^\infty e^{-t} e^{it\lambda} \, dt = \frac{1}{1 - i\lambda} , $$ {#eq:ston-laplace}
và $1/(1 - i\lambda) = i/(\lambda + i)$. Vậy nếu $U(t) = e^{itA}$ thì toán tử $\int_0^\infty e^{-t} U(t) \, dt$ phải là $i (A + i)^{-1}$. @fig:ston-laplace cho thấy trọng số và đường xoắn ốc của các tích phân riêng.

::: figure fig:ston-laplace {fig=n12-ston-laplace width=0.95}
(a) Trọng số $e^{-t}$ và $e^{-t} \cos 3t$. (b) Các tích phân riêng của @eq:ston-laplace với $\lambda = 3$, $0 \le T \le 8$, xoắn vào $1/(1 - 3i)$.
:::

::: theorem thm:ston-stone (Định lý Stone)
Cho $U$ là một nhóm unita liên tục mạnh trên $\mathcal{H}$, với toán tử sinh $A$. Khi đó $A$ có miền xác định trù mật và tự liên hợp, và $U(t) = e^{itA}$ với mọi $t$ thực. Nó là toán tử tự liên hợp duy nhất có tính chất này.
:::

Đây là **định lý Stone** [@stone1932b].

::: proof
Toán tử sinh tuyến tính, vì giới hạn tuyến tính. *Bước 1: tính bất biến.* Với $x \in D(A)$ và $s$ thực, $(U(t) U(s) x - U(s) x)/t = U(s) (U(t) x - x)/t \to i U(s) A x$, nên $U(s) x \in D(A)$ và $A U(s) x = U(s) A x$; như trong phần 3 của @prop:ston-exp, $s \mapsto U(s) x$ có đạo hàm $i A U(s) x$.

*Bước 2: miền xác định trù mật.* Với $\varphi \in C_c^\infty(\mathbb{R})$ và $x \in \mathcal{H}$, cho $x_\varphi = \int \varphi(t) U(t) x \, dt$. Phép thế $t \mapsto t - s$ cho $(U(s) x_\varphi - x_\varphi)/s = \int (\varphi(t - s) - \varphi(t)) s^{-1} U(t) x \, dt$, và khi $s \to 0$ thương dưới dấu tích phân dần đều tới $-\varphi'(t)$, với giá nằm trong một tập compact cố định. Vậy $x_\varphi \in D(A)$ và $i A x_\varphi = -x_{\varphi'}$. Bây giờ cho $\varphi_n \ge 0$ có tích phân $1$ và giá trong $[-\frac1n, \frac1n]$. Khi đó $\lVert x_{\varphi_n} - x \rVert = \lVert \int \varphi_n(t) (U(t) x - x) \, dt \rVert \le \sup_{|t| \le 1/n} \lVert U(t) x - x \rVert \to 0$, nên $D(A)$ trù mật.

*Bước 3: $A$ đối xứng.* Đoạn thứ hai trong chứng minh phần 2 của @prop:ston-exp chỉ dùng $U(t)^* = U(-t)$, nên áp dụng được ở đây: $\langle A x, z \rangle = \langle x, A z \rangle$ với $x, z \in D(A)$.

*Bước 4: $\operatorname{ran}(A \pm i) = \mathcal{H}$.* Với $y \in \mathcal{H}$, cho $R_+ y = \int_0^\infty e^{-t} U(t) y \, dt$, hội tụ vì $\lVert e^{-t} U(t) y \rVert = e^{-t} \lVert y \rVert$. Với $s \ne 0$ thực, phép thế $t \mapsto t - s$ cho, với $\int_0^s = -\int_s^0$ khi $s < 0$,
$$ \frac{U(s) R_+ y - R_+ y}{s} = \frac{e^s - 1}{s} R_+ y - \frac{e^s}{s} \int_0^s e^{-t} U(t) y \, dt \to R_+ y - y . $$
Vậy $R_+ y \in D(A)$ và $i A R_+ y = R_+ y - y$, tức là $(I - iA) R_+ y = y$. Vì $I - iA = -i(A + i)$, mọi $y$ nằm trong $\operatorname{ran}(A + i)$. Nhóm $V(t) = U(-t)$ có toán tử sinh $-A$, trực tiếp từ @def:ston-generator, nên cùng lập luận đó cho $(I + iA) R_- = I$ với $R_- y = \int_0^\infty e^{-t} U(-t) y \, dt$, và $I + iA = i(A - i)$. Vậy $\operatorname{ran}(A - i) = \mathcal{H}$. Theo @thm:sadj-basic-criterion, $A$ tự liên hợp.

*Bước 5: $U(t) = e^{itA}$.* Cho $V(t) = e^{itA}$, và cho $x \in D(A)$. Theo bước 1 và phần 3 của @prop:ston-exp, $w(t) = U(t) x - V(t) x$ nằm trong $D(A)$ và khả vi với $w'(t) = i A w(t)$. Khi đó $\frac{d}{dt} \lVert w \rVert^2 = 2 \operatorname{Re} \langle w, i A w \rangle = 0$, vì $\langle w, A w \rangle$ thực. Vì $w(0) = 0$ nên $w = 0$. Vậy các toán tử bị chặn $U(t)$ và $V(t)$ trùng nhau trên tập trù mật $D(A)$, và do đó trùng nhau khắp nơi.

*Bước 6: tính duy nhất.* Nếu $U(t) = e^{itB}$ với $B$ tự liên hợp, thì $B$ là toán tử sinh của $U$ theo phần 2 của @prop:ston-exp, nên $B = A$.
:::

Bước 4 đã tìm ra giải thức: $(A + i)^{-1} = -i R_+$, nên với $R(z) = (z - A)^{-1}$,
$$ R(-i) = i \int_0^\infty e^{-t} U(t) \, dt , $$ {#eq:ston-resolvent-laplace}
dạng toán tử của @eq:ston-laplace.

Vậy $A \mapsto e^{itA}$ là một song ánh giữa các toán tử tự liên hợp và các nhóm unita liên tục mạnh trên $\mathcal{H}$. Tính liên tục yếu là đủ (@exr:ston-weak-continuity), và trên một không gian khả li thì tính đo được của $t \mapsto \langle y, U(t) x \rangle$ cũng đủ, theo một định lý của von Neumann [@vonneumann1932c] mà ta không chứng minh.

::: check chk:ston-stone
1. Cho $U$ là một nhóm unita liên tục mạnh với toán tử sinh $A$, và cho $V(t) = U(ct)$ với một số thực $c \ne 0$. Từ @def:ston-generator, chứng minh rằng $V$ có toán tử sinh $cA$.
2. Cho $\lambda \in \mathbb{R}$. Tính $\int_0^T e^{-t} e^{it\lambda} \, dt$, và chứng minh rằng khoảng cách của nó tới $1/(1 - i\lambda)$ là $e^{-T} / \sqrt{1 + \lambda^2}$.
:::
