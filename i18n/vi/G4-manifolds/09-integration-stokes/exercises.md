---
title: Bài tập
source: content/G4-manifolds/09-integration-stokes/exercises.md
source_hash: "afd6fcb4"
translator: agent
reviewed_by: ""
---

::: exercise exr:stk-circle-xdy {level=1}
Tính $\int_{S^1} x \, dy$ trên đường tròn đơn vị định hướng ngược chiều kim đồng hồ theo ba cách: với bản đồ $c(t) = (\cos t, \sin t)$, với bản đồ $t \mapsto (\cos 2t, \sin 2t)$ trên $(0, \pi)$, và bằng @prop:stk-green.
:::

::: exercise exr:stk-annulus {level=1}
Cho $A = \{1 \le |x| \le 2\}$ trong $\mathbb{R}^2$ với định hướng chuẩn.

1. Tìm vectơ tiếp xúc đơn vị dương của $\partial A$ tại $(2, 0)$ và tại $(1, 0)$, theo @def:stk-boundary-orientation.
2. Kiểm tra @thm:stk-stokes với $\omega = x \, dy$ trên $A$.
:::

::: exercise exr:stk-rp1 {level=1}
Chứng minh rằng $\mathbb{R}P^1$ định hướng được theo hai cách: bằng @prop:stk-projective, và bằng một vi phôi $\mathbb{R}P^1 \to S^1$ cho bởi $[\cos t, \sin t] \mapsto (\cos 2t, \sin 2t)$.
:::

::: exercise exr:stk-preserving {level=1}
Xác định ánh xạ nào trong các ánh xạ sau bảo toàn định hướng: ánh xạ xuyên tâm đối của $S^1$; phép phản xạ $(x, y, z) \mapsto (x, y, -z)$ của $S^2$ với định hướng hướng ra ngoài; ánh xạ $(\theta, \varphi) \mapsto (\varphi, \theta)$ của $T^2$; ánh xạ $(\theta, \varphi) \mapsto (\theta + \varphi, \varphi)$ của $T^2$.
:::

::: exercise exr:stk-rp2-mobius {level=2}
Hãy đưa ra một chứng minh thứ hai rằng $\mathbb{R}P^2$ không định hướng được.

1. Cho $C = \{[x, y, z] : z^2 \ge 1/2\}$ trong $\mathbb{R}P^2$, ảnh của hai chỏm cực của $S^2$. Chứng minh rằng $\mathbb{R}P^2 \setminus C$ là ảnh của dải $|z| < 1/\sqrt{2}$ của $S^2$, với các điểm xuyên tâm đối được đồng nhất.
2. Chứng minh rằng tập mở này vi phôi với dải Möbius mở $E_1$ của @ex:vbd-mobius-band.
3. Kết luận bằng @prop:stk-mobius.
:::

::: exercise exr:stk-sphere-radius {level=2}
Cho $S_r$ là mặt cầu bán kính $r$ trong $\mathbb{R}^3$ với định hướng hướng ra ngoài.

1. Chứng minh rằng $\frac{1}{r}\Phi = \frac{1}{r}(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)$ có thu hẹp là dạng diện tích của $S_r$.
2. Tính diện tích của $S_r$ từ phần 1 bằng @prop:stk-gauss, và tính lại trong bản đồ tọa độ cầu.
3. Tính $\int_{S_r} \Phi / r^3$, và giải thích vì sao nó không phụ thuộc vào $r$ bằng @thm:stk-stokes trên miền $r_1 \le |x| \le r_2$.
:::

::: exercise exr:stk-torus-angles {level=2}
Trên mặt xuyến của @prop:stk-torus-area, các dạng góc $du$ và $dv$ là các $1$-dạng đóng.

1. Chứng minh rằng $\int_{T} du \wedge dv = 4\pi^2$ với định hướng hướng ra ngoài, bằng @lem:stk-null-sets.
2. Biểu diễn dạng diện tích $\mu$ dưới dạng $f \, du \wedge dv$, và tính $\int_T z^2 \mu$.
3. Chứng minh rằng $du \wedge dv$ không khớp.
:::

::: exercise exr:stk-green-area {level=2}
Theo @prop:stk-green, diện tích của một miền compact $D$ có biên trơn là $\frac{1}{2} \int_{\partial D} (x \, dy - y \, dx)$.

1. Tìm diện tích của elip $x^2/a^2 + y^2/b^2 \le 1$.
2. Tìm diện tích bên trong đường hình tim $r = 1 + \cos t$, có biên trơn trừ tại gốc tọa độ. Giải thích vì sao công thức vẫn đúng.
:::

::: exercise exr:stk-s3-volume {level=2}
Ánh xạ $\psi(\eta, a, b) = (\cos\eta \cos a, \cos\eta \sin a, \sin\eta \cos b, \sin\eta \sin b)$ trên $(0, \pi/2) \times (0, 2\pi)^2$ là một bản đồ của $S^3$ bỏ sót một tập có độ đo không.

1. Chứng minh rằng $\psi_\eta$, $\psi_a$ và $\psi_b$ trực giao, và tính $\sqrt{\det g}$ với mêtric cảm sinh.
2. Chứng minh rằng $\operatorname{Vol}(S^3) = 2\pi^2$.
:::

::: exercise exr:stk-green-sphere {level=2}
Trên mặt cầu đơn vị, cho $z$ là độ cao, với $\Delta z = -2z$ (@ex:stk-cap).

1. Tính $\int_{S^2} z^2 \, dA$ trong bản đồ tọa độ cầu.
2. Dùng @prop:stk-green-identities để tìm $\int_{S^2} |\operatorname{grad} z|^2 \, dA$, và kiểm tra lại bằng độ dài $\sqrt{1 - z^2}$ của $\operatorname{grad} z$.
:::

::: exercise exr:stk-square-corners {level=3}
Hình vuông $Q = [0, 1]^2$ là một đa tạp có góc. Cho $\omega = P \, dx + R \, dy$ là một $1$-dạng trơn gần $Q$.

1. Viết $\partial Q$ thành bốn cạnh, mỗi cạnh mang định hướng của @def:stk-boundary-orientation tại các điểm trong của nó.
2. Chứng minh $\int_Q d\omega = \int_{\partial Q} \omega$ bằng định lý Fubini và định lý cơ bản của giải tích, như trong phần 1 của chứng minh @thm:stk-stokes.
3. Mở rộng chứng minh cho hình lập phương $[0, 1]^n$.
:::

::: exercise exr:stk-lie-orientable {level=3}
Cho $G$ là một nhóm Lie có số chiều $n$, và cho $E_1, \dots, E_n$ là các trường vectơ trơn với $E_i(gh) = d(L_g)_h E_i(h)$ với các phép tịnh tiến trái $L_g$, và chúng tạo thành một cơ sở tại phần tử đơn vị.

1. Chứng minh rằng $E_1(g), \dots, E_n(g)$ là một cơ sở của $T_gG$ với mỗi $g$.
2. Dùng khung đối ngẫu để dựng một dạng thể tích, và kết luận rằng $G$ định hướng được.
3. Suy ra lại rằng $SO(3)$ định hướng được, và so sánh với @thm:smf-so3.
:::

::: exercise exr:stk-klein-cover {level=3}
Cho $K$ là chai Klein, thương của $\mathbb{R}^2$ theo nhóm sinh bởi $a(t, v) = (t + 2\pi, -v)$ và $b(t, v) = (t, v + 2\pi)$.

1. Chứng minh rằng các ánh xạ của nhóm có $\det = 1$ tạo thành một nhóm con chỉ số $2$, sinh bởi $a^2$ và $b$.
2. Chứng minh rằng thương của $\mathbb{R}^2$ theo nhóm con này là một mặt xuyến, và nó là phủ kép định hướng của $K$ (@def:stk-orientation-cover).
3. Phủ kép định hướng của một đa tạp liên thông không định hướng được có luôn liên thông không? Hãy chứng minh câu trả lời của bạn.
:::

::: exercise exr:stk-outward-normal {level=3}
Hãy đưa ra một chứng minh thứ hai của @thm:stk-compact-hypersurface cho $M$ liên thông từ @thm:stk-jordan-brouwer, không dùng phần 3 của @lem:stk-crossing. Giả sử định lý tách đúng, và cho $N(p)$ là pháp tuyến đơn vị tại $p$ sao cho $p + tN(p)$ nằm trong thành phần không bị chặn với $t > 0$ nhỏ.

1. Chứng minh rằng $N$ xác định tốt.
2. Chứng minh rằng $N$ liên tục, bằng các hình trụ trong chứng minh của @lem:stk-crossing.
3. Giải thích vì sao chứng minh này là luẩn quẩn trong chương này, và phần nào của lập luận có thể phá vỡ vòng luẩn quẩn đó.
:::

::: exercise exr:stk-katz1979 {level=4 source=katz1979}
Katz lần theo lịch sử của định lý Stokes từ Green và Ostrogradsky tới Cartan [@katz1979].

1. Stokes đặt định lý thành câu hỏi 8 của kỳ thi Giải thưởng Smith tháng 2 năm 1854 [@stokes1905]. Hãy viết phát biểu của câu hỏi bằng ngôn ngữ của @prop:stk-classical-stokes.
2. Định lý xuất hiện lần đầu trong một bức thư của Thomson gửi Stokes năm 1850. Các phát biểu cổ điển đã để ngầm những giả thiết nào về mặt và bờ của nó, và @thm:stk-stokes làm rõ những giả thiết nào trong số đó?
3. Ostrogradsky trình bày định lý divergence ở Paris năm 1826 và 1827, và công bố nó năm 1831 trong một bài báo về dòng nhiệt [@ostrogradsky1831]. Hãy viết công thức của ông theo bảng đối chiếu của @lem:stk-dictionary.
:::

::: exercise exr:stk-samelson1969 {level=4 source=samelson1969}
Ghi chú của Samelson chứng minh rằng mỗi siêu mặt của $\mathbb{R}^n$ là tập con đóng đều định hướng được [@samelson1969]. Chương này chứng minh trường hợp compact theo ý tưởng của ông.

1. Bước nào của chứng minh @thm:stk-compact-hypersurface dùng tính compact? Với một siêu mặt là tập con đóng của $\mathbb{R}^n$ nhưng không compact, hãy chỉ ra cách một hàm dương liên tục $s_0(p)$ có thể thay hằng số $s_0$ trong bước đó.
2. Chứng minh rằng dải Möbius mở của N2, vốn là một siêu mặt của $\mathbb{R}^3$, không phải là một tập con đóng của $\mathbb{R}^3$.
3. Chứng minh rằng không có tập con đóng nào của $\mathbb{R}^3$ vừa vi phôi với $\mathbb{R}P^2$ vừa là một đa tạp con nhúng.
:::

::: exercise exr:stk-compute {level=2 compute=true}
Gói `examples/G4/integrate` tích phân các dạng trong bản đồ (@alg:stk-integrate, @alg:stk-stokes-check).

1. Dùng `SphereIntegral` để tính $\int_{S^2} \Phi_{\mathbf{F}}$ với $\mathbf{F} = (x^3, 0, 0)$, và so sánh với @prop:stk-gauss.
2. Dùng `HemisphereStokes` trên bán cầu trên với $20$ trường ngẫu nhiên từ `RandomField`, và báo cáo hiệu lớn nhất giữa hai vế.
3. Dùng `PuncturedTorusStokes` trên mặt xuyến với $R = 2$, $r = 3/4$ và một đĩa bán kính $1$ bị bỏ đi khỏi bản đồ góc. Giải thích dấu của tích phân trên biên.
4. Dùng `SO3Volume` để kiểm tra $\operatorname{Vol}(SO(3)) = 16\sqrt{2}\pi^2$ của @ex:stk-so3-volume, và báo cáo sai số giảm thế nào khi số nút tăng.
:::

::: exercise exr:stk-lean {level=2 lean=true}
Trong số chiều $1$, định lý Stokes là định lý cơ bản của giải tích. Trong Mathlib, nó là `intervalIntegral.integral_eq_sub_of_hasDerivAt`. Hãy dùng nó để chứng minh mệnh đề dưới đây.

```lean
example (f f' : ℝ → ℝ) (a b : ℝ) (hf : ∀ x ∈ Set.uIcc a b, HasDerivAt f (f' x) x)
    (hint : IntervalIntegrable f' MeasureTheory.volume a b) :
    ∫ x in a..b, f' x = f b - f a := by
  sorry
```
:::

::: lean exr:stk-lean
:::
