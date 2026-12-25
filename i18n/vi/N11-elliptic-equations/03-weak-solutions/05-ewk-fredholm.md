---
title: "Định lý luân phiên Fredholm"
source: content/N11-elliptic-equations/03-weak-solutions/05-ewk-fredholm.md
source_hash: "4bc6f5b5"
translator: agent
reviewed_by: ""
---

## Một phương trình có điều kiện đối với dữ liệu

Nếu không cộng thêm số hạng $\mu u$, bài toán Dirichlet có thể không giải được. Nhưng sự thất bại đó tuân theo một quy luật rõ ràng.

::: example ex:ewk-resonance (Cộng hưởng)
Cho $U = (0, 1)$ và $Lu = -u'' - \pi^2 u$. Hàm $s(x) = \sin \pi x$ là nghiệm của $Ls = 0$ với $s(0) = s(1) = 0$. Vậy nghiệm không duy nhất. Cho $u \in H_0^1(0, 1)$ là nghiệm của $Lu = f$ với $f \in L^2(0, 1)$. Thử phương trình này với $s$, và thử phương trình $Ls = 0$ với $u$:
$$ \int_0^1 f s \, dx = \int_0^1 (u' s' - \pi^2 u s) \, dx = 0 . $$
Vậy $f$ phải trực giao với $s$. Với $f = 1$ thì không có nghiệm, vì $\int_0^1 \sin \pi x \, dx = \frac2\pi$. Với $f = x - \frac12$ thì tích phân bằng $0$, và có các nghiệm:
$$ u(x) = \frac{1}{\pi^2} \Big( \frac12 - x - \frac12 \cos \pi x \Big) + t \sin \pi x , \qquad t \in \mathbb{R} . $$
:::

Trường hợp tổng quát cũng như vậy, với *dạng liên hợp* $a^*(v, u) = a(u, v)$. Khi các hệ số trơn, nó ứng với toán tử $L^* v = -\operatorname{div}(A^T \nabla v) - \operatorname{div}(b v) + c v$. Đặt
$$ \begin{gathered} N = \{ u \in H_0^1(U) : a(u, v) = 0 \text{ với mọi } v \in H_0^1(U) \} , \\ N^* = \{ v \in H_0^1(U) : a(u, v) = 0 \text{ với mọi } u \in H_0^1(U) \} . \end{gathered} $$
$N$ là tập các nghiệm của $Lu = 0$, và $N^*$ là tập các nghiệm của $L^* v = 0$.

::: theorem thm:ewk-fredholm (Định lý luân phiên Fredholm cho toán tử eliptic)
Cho $U$ bị chặn và $L$ eliptic đều với các hệ số bị chặn.

1. Hoặc $Lu = \ell$ có đúng một nghiệm yếu $u \in H_0^1(U)$ với mỗi $\ell \in H^{-1}(U)$, hoặc $N \ne \{0\}$.
2. $\dim N = \dim N^* < \infty$.
3. Phương trình $Lu = \ell$ có một nghiệm yếu $u \in H_0^1(U)$ khi và chỉ khi $\ell(v) = 0$ với mọi $v \in N^*$.
4. Nếu $N = \{0\}$, có một hằng số $C$ sao cho $\lVert u \rVert_{H^1(U)} \le C \lVert Lu \rVert_{H^{-1}(U)}$ với mọi $u \in H_0^1(U)$. Hằng số này chỉ phụ thuộc vào $U$ và các hệ số của $L$.
:::

::: proof
Kế hoạch: tìm nghịch đảo của $L + \mu$ với một $\mu$ lớn, và xem số hạng $\mu u$ như một nhiễu compact.

*Toán tử compact.* Cố định $\mu = \beta + \frac{a_0}{2} > 0$. Theo @thm:ewk-existence có một toán tử nghiệm bị chặn $G \colon H^{-1}(U) \to H_0^1(U)$ của $L + \mu$. Đặt $K g = \mu G g$ với $g \in L^2(U)$. Đây là một ánh xạ bị chặn từ $L^2(U)$ vào $H_0^1(U)$. Theo @thm:esm-rellich-kondrachov, phép bao hàm của $H_0^1(U)$ vào $L^2(U)$ là compact, nên $K$ là một toán tử compact trên $L^2(U)$.

*Phương trình trong $L^2$.* Một hàm $u \in H_0^1(U)$ là nghiệm của $Lu = \ell$ khi và chỉ khi $(L + \mu) u = \ell + \mu u$, tức là
$$ u - K u = G \ell . $$ {#eq:ewk-integral-equation}
Ngược lại, nếu $u \in L^2(U)$ thỏa mãn @eq:ewk-integral-equation, thì $u \in H_0^1(U)$, vì $G$ nhận giá trị ở đó. Vậy $N = \ker(1 - K)$. Theo @thm:fred-alternative, $1 - K$ là toàn ánh khi và chỉ khi nó là đơn ánh, và khi đó nghịch đảo của nó bị chặn. Đây là khẳng định 1: nếu $N = \{0\}$, ta giải @eq:ewk-integral-equation. Nếu $N \ne \{0\}$, nghiệm không duy nhất.

*Ước lượng.* Nếu $N = \{0\}$, thì $\lVert u \rVert \le C \lVert G\ell \rVert \le C' \lVert \ell \rVert_{H^{-1}(U)}$. Từ $u = G(\ell + \mu u)$ ta được cận trong $H^1(U)$. Đây là khẳng định 4.

*Toán tử liên hợp.* Dạng liên hợp cộng với $\mu \int_U uv \, dx$ bị chặn và cưỡng bức với cùng các hằng số, nên nó có một toán tử nghiệm $G^*$. Với $f, g \in L^2(U)$, đặt $u = Gf$ và $v = G^* g$. Khi đó
$$ \int_U (Gf) \, g \, dx = a(u, v) + \mu \int_U uv \, dx = \int_U f \, (G^* g) \, dx . $$
Vậy $K^* = \mu G^*$ là toán tử liên hợp của $K$ trong $L^2(U)$, và $N^* = \ker(1 - K^*)$ như ở trên. Với vô hướng thực, định lý Riesz-Fréchet đồng nhất toán tử chuyển vị $K'$ với $K^*$. Theo phần 2 của @thm:fred-alternative, hai số chiều này hữu hạn và bằng nhau. Đây là khẳng định 2.

*Tính giải được.* Theo @prop:fred-solvability, phương trình @eq:ewk-integral-equation có nghiệm khi và chỉ khi $\int_U (G \ell) \, v \, dx = 0$ với mọi $v \in N^*$. Với một $v$ như vậy ta có $v = \mu G^* v$. Đặt $w = G\ell$, ta được
$$ \int_U w v \, dx = a(w, G^* v) + \mu \int_U w \, G^* v \, dx = \ell(G^* v) = \frac1\mu \ell(v) . $$
Vậy điều kiện là $\ell(v) = 0$ với mọi $v \in N^*$.
:::

Nói bằng lời: *tính duy nhất kéo theo sự tồn tại*. Để chứng minh rằng một bài toán có nghiệm với mọi dữ liệu, chỉ cần chứng tỏ rằng $Lu = 0$ chỉ có nghiệm $0$. Nguyên lý cực đại của Chương 5 sẽ làm điều này với $c \ge 0$ và $b$ bị chặn bất kỳ.

Trong phần 3, điều kiện là cần với mọi phương trình tuyến tính, vì $\ell(v) = a(u, v) = 0$. Định lý nói rằng không còn trở ngại nào khác.

## Những số nào là ngoại lệ

::: corollary cor:ewk-spectrum (Các số ngoại lệ)
Cho $U$ và $L$ như trong @thm:ewk-fredholm. Gọi $\Sigma$ là tập mọi $\mu \in \mathbb{R}$ sao cho $Lu = \mu u$ có một nghiệm $u \ne 0$ trong $H_0^1(U)$. Khi đó $\Sigma \subset (-\beta, \infty)$, và mỗi khoảng bị chặn chỉ chứa hữu hạn điểm của $\Sigma$. Với $\mu \notin \Sigma$, phương trình $Lu - \mu u = \ell$ có đúng một nghiệm yếu $u \in H_0^1(U)$ với mỗi $\ell \in H^{-1}(U)$.
:::

::: proof
Cho $\mu \le -\beta$ và $Lu = \mu u$ với $u \in H_0^1(U)$. Theo @eq:ewk-energy, $0 = a(u, u) - \mu \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2$, nên $u = 0$ theo @eq:ewk-poincare. Do đó $\Sigma \subset (-\beta, \infty)$.

Đặt $\mu_0 = \beta + \frac{a_0}{2}$, và gọi $G$ là toán tử nghiệm của $L + \mu_0$. Khi đó $Lu = \mu u$ có nghĩa là $u = (\mu + \mu_0) G u$. Vậy với $\mu \in \Sigma$, số $\frac{1}{\mu + \mu_0}$ là một trị riêng của toán tử compact $G$ trên $L^2(U)$, hoặc trên phiên bản phức của không gian này. Theo @thm:fred-spectrum, chỉ có hữu hạn trị riêng thỏa mãn $\frac{1}{\mu + \mu_0} \ge \varepsilon$. Khẳng định cuối cùng là @thm:ewk-fredholm cho $L - \mu$.
:::

Với $L = -\Delta$, tập $\Sigma$ là tập các trị riêng $\lambda_k$ của N9 (@thm:psv-eigenfunctions). @fig:ewk-fredholm cho thấy nghiệm lớn lên thế nào khi $\mu$ tới gần một số ngoại lệ. Chương 8 nghiên cứu $\Sigma$ với $L$ tổng quát.

::: figure fig:ewk-fredholm {fig=n11-ewk-fredholm width=0.95}
Chuẩn $\lVert u \rVert$ trong $L^2(0, 1)$ của nghiệm của $-u'' - \mu u = f$, $u(0) = u(1) = 0$, theo $\frac{\mu}{\pi^2}$, trên thang lôgarit. (a) Với $f = x$, có một cực điểm tại mỗi trị riêng $\pi^2 k^2$. (b) Với $f = 1$, không có cực điểm tại $\mu = 4\pi^2$, vì $\int_0^1 \sin 2\pi x \, dx = 0$.
:::

::: check chk:ewk-fredholm
1. Với những $m \ge 1$ nào thì $-u'' - 4\pi^2 u = \sin m \pi x$ có một nghiệm trong $H_0^1(0, 1)$?
2. Cho $U$ bị chặn và $N = \{0\}$. Có phải $N^* = \{0\}$ không?
3. Chứng minh của @thm:ewk-fredholm dùng tính bị chặn của $U$ ở chỗ nào?
4. Hãy dùng tính duy nhất để chứng tỏ rằng $-u'' + 3u' = f$ có đúng một nghiệm trong $H_0^1(0, 1)$ với mỗi $f \in L^2(0, 1)$.
:::
