---
title: "Dữ liệu trong không gian đối ngẫu"
source: content/N11-elliptic-equations/03-weak-solutions/03-ewk-dual.md
source_hash: "edbddfa7"
translator: agent
reviewed_by: ""
---

## Những vế phải nào được phép

Trong @def:ewk-weak-solution, vế phải là một phiếm hàm tuyến tính bị chặn $\ell$ trên $H_0^1(U)$. Đây là lớp lớn nhất có nghĩa: nếu $u \in H^1(U)$, thì $v \mapsto a(u, v)$ là một phiếm hàm như vậy theo @eq:ewk-bounded. Vậy $L$ ánh xạ $H^1(U)$ vào không gian đối ngẫu của $H_0^1(U)$.

::: definition def:ewk-dual (Không gian đối ngẫu của $H_0^1$)
**Không gian Sobolev cấp âm** $H^{-1}(U)$ là không gian đối ngẫu của $H_0^1(U)$, với chuẩn
$$ \lVert \ell \rVert_{H^{-1}(U)} = \sup \big\{ \ell(v) : v \in H_0^1(U), \ \lVert v \rVert_{H^1(U)} \le 1 \big\} . $$
:::

Các phần tử của nó trông như thế nào?

::: proposition prop:ewk-dual (Các phần tử của $H^{-1}$)
1. Cho $f_0 \in L^2(U)$ và $F \in L^2(U; \mathbb{R}^n)$. Khi đó
$$ \ell(v) = \int_U (f_0 v + F \cdot \nabla v) \, dx $$ {#eq:ewk-dual}
thuộc $H^{-1}(U)$, với $\lVert \ell \rVert_{H^{-1}(U)}^2 \le \lVert f_0 \rVert^2 + \lVert F \rVert^2$. Ta viết $\ell = f_0 - \operatorname{div} F$.
2. Mỗi $\ell \in H^{-1}(U)$ có dạng này với $f_0$ và $F$ nào đó mà bất đẳng thức về chuẩn trong phần 1 trở thành đẳng thức.
3. Nếu $U$ bị chặn, mỗi $\ell \in H^{-1}(U)$ có dạng này với $f_0 = 0$.
:::

::: proof
*Phần 1* là bất đẳng thức Cauchy-Schwarz trong $L^2(U; \mathbb{R}^{n+1})$.

*Phần 2.* Theo định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) trong không gian Hilbert $H_0^1(U)$, có một $w \in H_0^1(U)$ sao cho $\ell(v) = \int_U (w v + \nabla w \cdot \nabla v) \, dx$ và $\lVert w \rVert_{H^1(U)} = \lVert \ell \rVert_{H^{-1}(U)}$. Lấy $f_0 = w$ và $F = \nabla w$.

*Phần 3.* Chứng minh vẫn như vậy, nhưng với một tích trong khác. @exr:ewk-dual yêu cầu bạn viết nó ra.
:::

Tên gọi $f_0 - \operatorname{div} F$ phù hợp với quy tắc cho $F$ trơn: khi đó $\int_U F \cdot \nabla v \, dx = -\int_U (\operatorname{div} F) \, v \, dx$ với các hàm thử $v$. Cặp $(f_0, F)$ không duy nhất. Chẳng hạn, nếu $U$ bị chặn, ta có thể cộng vào $F$ một vectơ hằng bất kỳ.

::: example ex:ewk-surface-charge (Điện tích trên một mặt)
Cho $U_1$ là một miền Lipschitz với $U_1 \Subset U$, $\Gamma = \partial U_1$ và $\sigma \in L^2(\Gamma)$. Phiếm hàm
$$ \ell(v) = \int_\Gamma \sigma \, v \, dS $$ {#eq:ewk-charge}
thuộc $H^{-1}(U)$, vì $|\ell(v)| \le \lVert \sigma \rVert_{L^2(\Gamma)} \lVert Tv \rVert_{L^2(\Gamma)} \le C \lVert v \rVert_{H^1(U)}$ theo @thm:esb-trace. Nhưng không có $f \in L^2(U)$ nào cho $\ell$, trừ khi $\sigma = 0$: các hàm thử ngoài $\Gamma$ cho thấy $f = 0$ hầu khắp nơi. Nếu $u$ trơn ở cả hai phía của $\Gamma$ và là nghiệm của $-\Delta u = \ell$, thì @eq:ewk-jump cho
$$ \nabla u_1 \cdot \nu - \nabla u_2 \cdot \nu = \sigma \qquad \text{trên } \Gamma . $$ {#eq:ewk-charge-jump}
Vậy một điện tích mặt tạo ra một chỗ gãy trong điện thế. Với mặt cầu đơn vị trong hình cầu $B_2 \subset \mathbb{R}^3$ và $\sigma = 1$, nghiệm với $u = 0$ trên $\partial B_2$ là $u = \frac12$ bên trong mặt cầu và $u = \frac{1}{|x|} - \frac12$ bên ngoài. Độ dốc nhảy từ $0$ xuống $-1$ (@fig:ewk-dual).
:::

::: figure fig:ewk-dual {fig=n11-ewk-dual width=0.95}
(a) Mặt cầu đơn vị với mật độ điện tích $\sigma = 1$ bên trong mặt cầu bán kính $2$ được nối đất, vẽ theo mặt cắt. Các mũi tên biểu diễn $-\nabla u$, bằng $0$ ở bên trong. (b) Điện thế $u$ dọc theo một bán kính, với điểm gãy tại $r = 1$. (c) Độ dốc $u_r$, có bước nhảy $-\sigma$.
:::

Một điện tích tại một điểm thì không còn được phép khi $n \ge 2$. Theo @exr:esb-point-capacity, có các hàm thử $v_j$ với $v_j(0) = 1$ và $\lVert v_j \rVert_{H^1} \to 0$, nên $v \mapsto v(0)$ không bị chặn. Khi $n = 1$ thì phiếm hàm này bị chặn (@exr:esb-product).

## Đừng đồng nhất quá nhiều

Có thể đồng nhất một không gian Hilbert với không gian đối ngẫu của nó, theo định lý Riesz-Fréchet. Ở đây ta có hai không gian Hilbert, và ta chỉ làm được điều này với một trong hai.

Ta luôn đồng nhất $L^2(U)$ với không gian đối ngẫu của nó: $f$ là phiếm hàm $v \mapsto \int_U fv \, dx$. Với lựa chọn này
$$ H_0^1(U) \subset L^2(U) \subset H^{-1}(U) . $$ {#eq:ewk-triple}
Phép bao hàm thứ hai là đơn ánh, vì các hàm thử trù mật trong $L^2(U)$. Nếu ta cũng đồng nhất $w \in H_0^1(U)$ với phiếm hàm $v \mapsto \int_U (wv + \nabla w \cdot \nabla v) \, dx$, thì $w$ sẽ đại diện cho hai phiếm hàm cùng một lúc: cho chính nó và cho $w - \Delta w$.

::: pitfall pit:ewk-identify (Ở đây phép đẳng cấu Riesz là một toán tử)
Phép đẳng cấu Riesz từ $H_0^1(U)$ tới $H^{-1}(U)$ không phải là một cách đổi tên vô hại. Nó là toán tử vi phân $w \mapsto w - \Delta w$, và nghịch đảo của nó giải một bài toán biên.
:::

::: check chk:ewk-dual
1. Cho $U = (-1, 1)$ và $\ell(v) = v(0)$. Hãy tìm $F$ sao cho $\ell(v) = \int_{-1}^1 F v' \, dx$, và giải $-u'' = \ell$ với $u(\pm 1) = 0$.
2. Với những số $a$ nào thì hàm $|x|^{-a}$ thuộc $H^{-1}(B_1)$ khi $n = 1$, nếu $\ell(v) = \int |x|^{-a} v \, dx$ phải hội tụ với mọi $v \in H_0^1(-1, 1)$?
3. Cho $u \in H_0^1(U)$ với $U$ bị chặn. Hãy chứng tỏ rằng $\lVert \nabla u \rVert^2 \le \lVert \Delta u \rVert_{H^{-1}(U)} \lVert u \rVert_{H^1(U)}$.
:::
