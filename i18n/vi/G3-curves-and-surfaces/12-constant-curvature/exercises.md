---
title: "Bài tập"
source: content/G3-curves-and-surfaces/12-constant-curvature/exercises.md
source_hash: "fce532a9"
translator: agent
reviewed_by: ""
---

::: exercise exr:ccs-pseudosphere-curvature {level=1}
Cho $\mathbf{x}(v, \lambda) = \big( \sin v\cos\lambda, \ \sin v\sin\lambda, \ \cos v + \log\tan\frac{v}{2} \big)$ với $\pi/2 < v < \pi$, mặt giả cầu của @def:ccs-pseudosphere theo tham số của đường tractrix.

1. Chứng tỏ rằng $E = \cot^2 v$, $F = 0$ và $G = \sin^2 v$.
2. Chứng tỏ rằng $\mathbf{N} = (\cos v\cos\lambda, \ \cos v\sin\lambda, \ -\sin v)$ là một pháp tuyến đơn vị, và $e = \cot v$, $f = 0$ và $g = -\sin v\cos v$.
3. Tìm $K$ mà không dùng độ dài cung của @prop:ccs-pseudosphere.
:::

::: exercise exr:ccs-tractrix-length {level=1}
1. Chứng tỏ rằng cung của đường tractrix @eq:ccs-tractrix từ điểm lùi tới $\boldsymbol{\beta}(v)$ có độ dài $\lvert \log\sin v \rvert$.
2. Tìm độ dài và độ cao $z$ của cung từ điểm lùi tới điểm của nửa trên có $x = \frac12$.
3. Trên nửa trên, gọi $s$ là độ dài tính từ điểm lùi và $z$ là độ cao. Chứng tỏ rằng $s - z \to 1 - \log 2$ khi $v \to \pi$.
:::

::: exercise exr:ccs-pseudosphere-area {level=1}
1. Chứng tỏ rằng mặt giả cầu có diện tích $2\pi$.
2. Mặt giả cầu và trục bao một vật thể tròn xoay. Chứng tỏ rằng thể tích của nó là $\pi/3$.
3. So sánh cả hai số với các số của một nửa mặt cầu bán kính $1$.
:::

::: exercise exr:ccs-half-circles {level=2}
Bài tập này tìm các đường trắc địa của $\mathbb{H}$ từ các phép đẳng cự của nó, không dùng chứng minh của @thm:ccs-hyperbolic-geodesics.

1. Chứng tỏ rằng $u = 0$, $v = e^t$ là nghiệm của @eq:ccs-hyperbolic-geodesics.
2. Chứng tỏ rằng phép nghịch đảo $z \mapsto z/\lvert z \rvert^2$ biến nửa đường thẳng $u = 1$ lên nửa đường tròn $\lvert z - \frac12 \rvert = \frac12$, $v > 0$.
3. Một phép đẳng cự biến đường trắc địa thành đường trắc địa. Dùng điều này và các phép đẳng cự của @thm:ccs-hyperbolic-curvature để chứng tỏ rằng mỗi nửa đường tròn $(u - a)^2 + v^2 = r^2$, $v > 0$, mang một đường trắc địa.
:::

::: exercise exr:ccs-distance {level=2}
1. Cho $\boldsymbol{\alpha}$ là một đường cong trơn từng khúc trong $\mathbb{H}$ từ $(0, 1)$ tới $(0, 2)$. Chứng tỏ rằng độ dài của nó ít nhất là $\log 2$, với dấu bằng cho đoạn thẳng đứng. Vậy khoảng cách giữa hai điểm là $\log 2$.
2. Tìm độ dài của cung trắc địa từ $(0, 1)$ tới $(2, 1)$, và so sánh nó với độ dài của đoạn nằm ngang giữa hai điểm.
:::

::: exercise exr:ccs-spindle-axis {level=2}
Cho $S$ là một mặt chính quy chứa một điểm $\mathbf{p}$ của trục $z$, và giả sử rằng $S$ bỏ đi $\mathbf{p}$ là một mặt tròn xoay quanh trục $z$ với $K = 1$, gần $\mathbf{p}$.

1. Chứng tỏ rằng mặt phẳng tiếp xúc của $S$ tại $\mathbf{p}$ nằm ngang. Dùng các phép quay quanh trục, chúng biến $S$ thành chính nó.
2. Chứng tỏ rằng đường cong sinh $\varphi = C\cos s$ của @thm:ccs-revolution có $\lvert \varphi' \rvert \to 1$ tại $\mathbf{p}$, và suy ra $C = 1$.
3. Vậy các mặt tròn xoay duy nhất có $K = 1$ gặp trục tại các điểm chính quy là các mảnh của mặt cầu bán kính $1$. Vì sao đỉnh của một mặt hình con suốt không phải là một điểm chính quy? So sánh với @prop:rsf-cone.
:::

::: exercise exr:ccs-angle-sum {level=2}
Cho $T$ là tam giác trắc địa trong $\mathbb{H}$ với các đỉnh $A = (0, 1)$, $B = (0, 2)$ và $C = (1, 1)$.

1. Tìm các đường trắc địa qua từng cặp đỉnh.
2. Chứng tỏ rằng các góc tại $A$ và $B$ là $\arctan 2$ và góc tại $C$ là $\arccos\frac45$.
3. Tìm diện tích của $T$ theo @prop:ccs-hyperbolic-area, và chứng tỏ rằng nó bằng $\arctan\frac{7}{24}$.
:::

::: exercise exr:ccs-minding-explicit {level=3}
Bài tập này viết các mặt của @thm:ccs-revolution có $K = -1$ thành các mảnh của $\mathbb{H}$, như @thm:ccs-minding nói chúng phải là.

1. Kiểu hyperboloid có mêtric $ds^2 + C^2\cosh^2 s\,d\theta^2$. Đặt $t = C\theta$ và $z = e^t(\tanh s + i\operatorname{sech} s)$. Chứng tỏ rằng $\lvert dz \rvert^2/v^2 = ds^2 + \cosh^2 s\,dt^2$. Vậy ánh xạ $(s, \theta) \mapsto z$ là một phép đẳng cự địa phương vào $\mathbb{H}$.
2. Mô tả ảnh của các kinh tuyến và của các vĩ tuyến. Chứng tỏ rằng ánh xạ là một đối một trên $0 \le \theta < 2\pi$, và phép vị tự $z \mapsto e^{2\pi C}z$ đồng nhất ảnh của $\theta = 0$ và $\theta = 2\pi$.
3. Kiểu nón có mêtric $ds^2 + C^2\sinh^2 s\,d\theta^2$. Tìm một phép đẳng cự địa phương vào $\mathbb{H}$ bằng tọa độ cực trắc địa quanh $(0, 1)$. Với $C$ nào nó là một đối một trên $0 \le \theta < 2\pi$?
:::

::: exercise exr:ccs-codazzi-lines {level=3}
1. Dẫn ra @eq:ccs-codazzi-lines từ các phương trình Codazzi-Mainardi của @thm:egr-codazzi với $F = f = 0$, rồi dẫn ra @eq:ccs-ev-gu.
2. Kiểm tra @eq:ccs-ev-gu trên mặt xuyến của @fig:ccs-hilbert-lemma, với bản đồ theo các đường cong chính $(\bar u, \bar v) = (v, u)$, trong đó $\mathbf{x}_{\bar u}$ có hướng của $k_1 = 1$.
3. Trên mặt cầu đơn vị, $k_1$ có cực đại và $k_2$ có cực tiểu tại mỗi điểm, và $K = 1$. Giả thiết nào của @thm:ccs-hilbert-lemma không thỏa mãn?
:::

::: exercise exr:ccs-net-angles {level=3}
Cho $\mathbf{x}$ là một bản đồ như trong @thm:ccs-chebyshev, và cho $R = [u_1, u_2] \times [v_1, v_2]$ nằm trong miền xác định của nó. Viết $\theta_{ij} = \theta(u_i, v_j)$ và gọi $A$ là diện tích của $\mathbf{x}(R)$.

1. Chứng tỏ rằng các góc trong của tứ giác $\mathbf{x}(R)$ tại các góc $\mathbf{x}(u_1, v_1)$, $\mathbf{x}(u_2, v_1)$, $\mathbf{x}(u_2, v_2)$ và $\mathbf{x}(u_1, v_2)$ của nó là $\theta_{11}$, $\pi - \theta_{21}$, $\theta_{22}$ và $\pi - \theta_{12}$.
2. Dùng @prop:ccs-net-area để chứng tỏ rằng tổng bốn góc là $2\pi + A$. So sánh với tổng các góc của một tứ giác trong mặt phẳng.
3. Dùng @thm:lgb-gauss-bonnet, định lý Gauss-Bonnet địa phương, để tìm tích phân của độ cong trắc địa dọc theo biên của $\mathbf{x}(R)$.
:::

::: exercise exr:ccs-sine-gordon-gauss {level=3}
Bài tập này chứng minh @thm:ccs-sine-gordon từ các phương trình của hệ khung, không dùng công thức Brioschi. Cho $\mathbf{x}$ là một bản đồ với @eq:ccs-chebyshev-metric, $e = g = 0$ và $f = \sin\theta$.

1. Chứng tỏ rằng $\mathbf{x}_{uu} \cdot \mathbf{x}_u = 0$ và $\mathbf{x}_{uu} \cdot \mathbf{x}_v = -\theta_u\sin\theta$, và dẫn ra công thức cho $\mathbf{x}_{uu}$ trong @eq:ccs-frame. Dẫn ra công thức cho $\mathbf{N}_u$ theo cùng cách.
2. Tính $(\mathbf{x}_{uu})_v$ và $(\mathbf{x}_{uv})_u$ trong hệ khung $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$. So sánh các thành phần của chúng theo $\mathbf{x}_v$, và chứng tỏ rằng $\theta_{uv} = \sin\theta$.
:::

::: exercise exr:ccs-pseudosphere-net {level=3}
Cho $\mathbf{x}(s, \lambda)$ là bản đồ @eq:ccs-chart của mặt giả cầu, với $\varphi = e^{-s}$, và đặt $V = e^s$.

1. Các vĩ tuyến có độ cong pháp tuyến $k_p = \psi'/\varphi$ và các kinh tuyến có $k_m = -1/k_p$. Chứng tỏ rằng các đường tiệm cận thỏa mãn $d\lambda/ds = \pm 1/\sqrt{1 - e^{-2s}}$, và chúng là các đường cong $\lambda = c \pm \operatorname{arcosh} V$.
2. Chứng tỏ rằng cung của một đường tiệm cận từ cạnh tới vĩ tuyến $V$ có độ dài $\operatorname{arcosh} V$, và nó gặp kinh tuyến dưới góc $\alpha$ với $\sin\alpha = 1/V$.
3. Đặt $u = -\frac12(\operatorname{arcosh} V + \lambda)$ và $v = -\frac12(\operatorname{arcosh} V - \lambda)$. Chứng tỏ rằng $u$ và $v$ là các độ dài cung trên hai họ, rằng $u + v = -\operatorname{arcosh} V < 0$, và góc $\theta = 2\alpha$ của lưới là nghiệm kink $4\arctan e^{u + v}$ của @ex:ccs-kink.
4. Dùng @thm:egr-bonnet-unique để chứng tỏ rằng mặt của nghiệm kink là mặt giả cầu, sai khác một phép dời hình.
:::

::: exercise exr:ccs-compute-net {level=3 compute=true}
Cho $\theta = \pi/2$ trên hai đường thẳng $u = 0$ và $v = 0$.

1. Chứng tỏ rằng một hàm có dạng $\theta = g(uv)$ là nghiệm của @eq:ccs-sine-gordon khi $z g''(z) + g'(z) = \sin g(z)$, và $g(0) = \pi/2$ buộc $g'(0) = 1$.
2. Chạy `Goursat` với $a_i = b_j = \pi/2$, $h = 0.01$ và $n = 150$. Tìm $\theta(1, 1)$, và điểm trên đường chéo $u = v$ nơi $\theta$ đạt tới $\pi$.
3. Chạy `Surface` trên hình vuông $[0, 1.2]^2$. Chứng tỏ rằng ảnh của hai cạnh nằm trên các trục là các đường thẳng vuông góc với nhau, và giải thích điều này bằng @eq:ccs-frame. Kiểm tra bằng `Curvature` rằng $K$ gần $-1$.
:::

::: exercise exr:ccs-lean {level=2 lean=true}
Chứng minh của @prop:ccs-net-area kết thúc bằng một bất đẳng thức cho bốn góc trong $(0, \pi)$, và @ex:ccs-kink dùng công thức cho $\sin\theta$ theo nửa góc. Hoàn thành chứng minh của cả hai sự kiện. Bổ đề `Real.sin_two_mul` nói rằng $\sin(2x) = 2\sin x\cos x$.

```lean
example (a b c d : ℝ) (ha : 0 < a) (ha' : a < Real.pi) (hb : 0 < b) (hb' : b < Real.pi)
    (hc : 0 < c) (hc' : c < Real.pi) (hd : 0 < d) (hd' : d < Real.pi) :
    -(2 * Real.pi) < a - b - c + d ∧ a - b - c + d < 2 * Real.pi ∧
    ∀ x : ℝ, 2 * Real.sin (x / 2) * Real.cos (x / 2) = Real.sin x := by
  sorry
```

Chặn trên dùng những giả thiết nào, và chặn dưới dùng những giả thiết nào?
:::

::: lean exr:ccs-lean
:::

::: exercise exr:ccs-minding-source {level=4 source=minding1839}
Đọc bài báo năm 1839 của Minding [@minding1839] và các nhận xét của ông về các mặt có độ cong hằng. Câu hỏi của ông là khi nào hai mặt có thể trải lên nhau, tức là khi nào có một phép đẳng cự giữa chúng. Ông nói rằng hai mặt có cùng độ cong hằng có thể trải lên nhau theo vô số cách. Giải thích khẳng định này bằng @thm:ccs-minding: cách chọn $\bar p$ và $L$ cho bao nhiêu tham số tự do? Minding cũng đưa ra các mặt tròn xoay có độ cong âm hằng. Ghép chúng với ba kiểu của @thm:ccs-revolution.
:::

::: exercise exr:ccs-beltrami-source {level=4 source=beltrami1868}
Đọc tiểu luận năm 1868 của Beltrami [@beltrami1868]. Ông dùng các tọa độ trong một đĩa $u^2 + v^2 < a^2$ trong đó mỗi đường trắc địa là một dây cung, và ông tìm ra góc song song $\Delta$ của Lobachevsky cho một điểm ở khoảng cách $\delta$ tới một đường trắc địa, với $\tan\frac{\Delta}{2} = e^{-\delta/R}$.

1. Lấy $R = 1$. Trong $\mathbb{H}$, cho $\gamma$ là nửa đường tròn $u^2 + v^2 = 1$ và cho $P = (0, e^\delta)$ với $\delta > 0$. Chứng tỏ rằng $P$ có khoảng cách $\delta$ tới $\gamma$ dọc theo đường thẳng đứng.
2. Tìm đường trắc địa qua $P$ tiến tới đầu mút $(1, 0)$ của $\gamma$, và chứng tỏ rằng nó hợp với đường thẳng đứng góc $\Delta$ với $\tan\Delta\sinh\delta = 1$. Chứng tỏ rằng đây là công thức của Beltrami.
3. Beltrami nói rằng mặt tròn xoay của đường tractrix chỉ tương ứng với một phần của đĩa của ông, và mỗi điểm của mặt tương ứng với vô số điểm của phần này. Giải thích cả hai khẳng định bằng @ex:ccs-pseudosphere-map.
:::

::: exercise exr:ccs-liebmann-source {level=4 source=liebmann1899}
Liebmann gọi định lý của mình là một tính chất mới của mặt cầu [@liebmann1899]. Minding đã hỏi liệu một mặt cầu có thể bị uốn hay không, tức là bị biến dạng qua một họ các mặt sao cho hai mặt bất kỳ trong họ là đẳng cự.

1. Chứng tỏ bằng @thm:ccs-liebmann rằng một mặt cầu bán kính $1$ không thể bị uốn. Chứng minh dùng định lý nào của Chương 7?
2. Chứng tỏ rằng một mảnh của mặt cầu có thể bị uốn, bằng các mặt hình con suốt và mặt phình của @ex:ccs-spindle.
3. Chứng tỏ bằng @thm:gcv-compact-elliptic rằng không có mặt compact nào có độ cong hằng $K \le 0$. Vậy các mặt cầu là các mặt compact duy nhất có độ cong hằng.
:::

::: exercise exr:ccs-hilbert-source {level=4 source=hilbert1901}
Đọc bài báo năm 1901 của Hilbert [@hilbert1901]. Ông chứng minh rằng không có mặt giải tích nào trong không gian có độ cong âm hằng và không có điểm kỳ dị, và ông đưa ra một chứng minh mới cho định lý Liebmann.

1. Những bước nào của chứng minh của @thm:ccs-hilbert dùng nhiều hơn dạng cơ bản thứ nhất? Bước nào là lý do khiến định lý không đúng cho các mặt trừu tượng như $\mathbb{H}$?
2. Chứng minh của @thm:ccs-hilbert không dùng chuỗi lũy thừa. Nó cần giả thiết nào về mặt thay cho tính giải tích?
3. Mặt giả cầu có một cạnh. Chứng tỏ rằng một kinh tuyến chạm tới cạnh sau một độ dài hữu hạn, và suy ra bằng @thm:ccs-hopf-rinow rằng mặt giả cầu không đầy đủ. Dùng các độ cong chính của @exr:ccs-pseudosphere-net để chứng tỏ rằng không có mặt chính quy nào có $K = -1$ chứa mặt giả cầu và một điểm của cạnh của nó.
:::

::: exercise exr:ccs-flat-torus-source {level=4 source=borrelli2012}
Đọc bài báo của Borrelli, Jabrane, Lazarus và Thibert [@borrelli2012]. Mặt xuyến vuông dẹt là mặt trừu tượng $\mathbb{R}^2/\mathbb{Z}^2$ với $ds^2 = du^2 + dv^2$.

1. Chứng tỏ rằng không có mặt chính quy compact nào trong $\mathbb{R}^3$ đẳng cự với mặt xuyến dẹt. Vì sao phép nhúng của bài báo không mâu thuẫn với điều này?
2. Cách dựng bắt đầu với một ánh xạ co ngắn, và mỗi nếp gợn thêm vào mêtric một số hạng $c\,\ell^2$, trong đó $\ell$ là một dạng tuyến tính theo $du$ và $dv$ và $c > 0$. Vì sao một nếp gợn không thể sửa một khiếm khuyết có dạng $\varepsilon(du^2 + dv^2)$, và vì sao các tác giả tạo nếp gợn theo nhiều hướng?
3. Tóm tắt của bài báo gọi phép nhúng là một cấu trúc vừa $C^1$ vừa fractal. Hai từ đó mô tả những tính chất nào của mặt giới hạn?
:::
