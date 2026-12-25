---
title: Bài tập
source: content/G4-manifolds/10-de-rham/exercises.md
source_hash: "c69b8450"
translator: agent
reviewed_by: ""
---

::: exercise exr:drc-two-circles {level=1}
Cho $M$ là hợp rời của hai đường tròn. Hãy tìm $H^0(M)$ và $H^1(M)$, và cho một cơ sở của mỗi nhóm dưới dạng các lớp của những dạng tường minh.
:::

::: exercise exr:drc-winding-twice {level=1}
Cho $\gamma(t) = (\cos 2t, \sin 2t)$ với $t \in [0, 2\pi]$, một vòng trong $\mathbb{R}^2 \setminus \{0\}$ đi hai lần quanh gốc tọa độ. Hãy tính $\int_\gamma d\theta$ từ định nghĩa. Sau đó cho $\omega$ là một $1$-dạng đóng trên $\mathbb{R}^2 \setminus \{0\}$ với $\int_{S^1} \omega = 1$. Hãy tìm $\int_\gamma \omega$ mà không cần tính.
:::

::: exercise exr:drc-circle-cube {level=1}
Cho $F(z) = z^3$ trên đường tròn đơn vị. Hãy tìm $\deg F$ theo hai cách: bằng @eq:drc-degree với $\omega = d\theta$, và bằng cách đếm các nghịch ảnh của $1$ cùng với dấu của chúng.
:::

::: exercise exr:drc-punctured-plane {level=2}
Hãy chứng minh $H^1(\mathbb{R}^2 \setminus \{0\}) \cong \mathbb{R}$ mà không dùng @ex:drc-punctured, bằng cách dùng nguyên hàm @eq:drc-ray-primitive trên một nửa mặt phẳng.

1. Cho $\omega$ là một $1$-dạng đóng trên $\mathbb{R}^2 \setminus \{0\}$ với $\int_{S^1} \omega = 0$. Cho $P(r, t) = (r\cos t, r\sin t)$ trên $(0, \infty) \times \mathbb{R}$. Hãy dùng @thm:drc-poincare-lemma để chứng minh rằng $P^*\omega = dg$ với một hàm $g$.
2. Hãy chứng minh rằng $g(r, t + 2\pi) = g(r, t)$, nên $g$ là kéo lùi của một hàm $f$ với $df = \omega$.
3. Hãy kết luận rằng $[\omega] \mapsto \int_{S^1} \omega$ là một đẳng cấu.
:::

::: exercise exr:drc-antipodal-s2 {level=2}
Cho $a$ là ánh xạ xuyên tâm đối của $S^2$ và $\sigma = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ thu hẹp lên $S^2$.

1. Hãy chứng minh rằng $a^*\sigma = -\sigma$, và dùng @eq:drc-degree để kết luận rằng $\deg a = -1$.
2. Hãy tìm lại $\deg a$ bằng @prop:drc-degree-count tại giá trị chính quy $(0, 0, 1)$.
:::

::: exercise exr:drc-torus-mv {level=2}
Hãy tính $H^1(T^2)$ bằng dãy Mayer-Vietoris của phủ trong phần 4 của chứng minh @prop:drc-torus. Hãy tìm hạng của mỗi ánh xạ trong đoạn $0 \to H^0(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2 \to H^1(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2$, và chứng minh rằng $\dim H^1(T^2) = 2$.
:::

::: exercise exr:drc-poincare-one {level=2}
Cho $U \subseteq \mathbb{R}^n$ là tập mở và hình sao đối với $0$, và $\omega = \sum_i a_i \, dx^i$ là một $1$-dạng đóng trên $U$. Cho $f(x) = \int_0^1 \sum_i a_i(tx) \, x^i \, dt$, như trong @eq:drc-ray-primitive.

1. Hãy đạo hàm dưới dấu tích phân, và dùng $\partial_j a_i = \partial_i a_j$ để chứng minh $\partial_j f(x) = \int_0^1 \frac{d}{dt} \big( t \, a_j(tx) \big) \, dt = a_j(x)$.
2. Hãy tính $f$ với $\omega = 2xy \, dx + x^2 \, dy$ trên $\mathbb{R}^2$.
3. Hãy chứng minh rằng công thức không đúng với $d\theta$ trên mặt phẳng bỏ đi tia $\{(x, 0) : x \le 0\}$, một tập hình sao đối với $(1, 0)$ nhưng không hình sao đối với $0$. Hãy cho một nguyên hàm đúng ở đó.
:::

::: exercise exr:drc-klein {level=3}
Chai Klein $K$ là thương của $T^2$ theo ánh xạ $g(\theta, \varphi) = (\theta + \pi, -\varphi)$, ánh xạ này không có điểm bất động và thỏa mãn $g \circ g = \mathrm{id}$.

1. Hãy chứng minh mệnh đề tương tự @lem:drc-invariant cho ánh xạ thương $T^2 \to K$.
2. Hãy tìm $g^*$ trên $H^1(T^2)$ và $H^2(T^2)$ trong các cơ sở của @prop:drc-torus.
3. Hãy kết luận rằng các số Betti của $K$ là $1, 1, 0$, và rằng $K$ không định hướng được.
:::

::: exercise exr:drc-points-removed {level=3}
Cho $p_1, \dots, p_m$ là các điểm phân biệt của $\mathbb{R}^n$, với $n \ge 2$.

1. Hãy chứng minh bằng quy nạp theo $m$, với Mayer-Vietoris, rằng $H^{n-1}(\mathbb{R}^n \setminus \{p_1, \dots, p_m\}) \cong \mathbb{R}^m$ và rằng các nhóm khác có bậc dương đều bằng $0$.
2. Với $n = 2$, hãy chứng minh rằng một $1$-dạng đóng trên mặt phẳng bỏ đi $m$ điểm là khớp khi và chỉ khi các tích phân của nó quanh $m$ đường tròn nhỏ, mỗi đường quanh một điểm, đều bằng $0$.
:::

::: exercise exr:drc-genus-two {level=3}
Cho $\Sigma_2$ là mặt giống $2$, hợp của hai tập mở $U$ và $V$, mỗi tập là một mặt xuyến bỏ đi một đĩa đóng, với $U \cap V$ là một hình vành khăn mở.

1. Hãy chứng minh rằng mặt xuyến bỏ đi một điểm có các số Betti $1, 2, 0$. Hãy dùng Mayer-Vietoris cho mặt xuyến, xem như hợp của mặt xuyến bỏ đi một điểm và một đĩa nhỏ.
2. Hãy chứng minh rằng mặt xuyến bỏ đi một đĩa đóng có cùng các nhóm với mặt xuyến bỏ đi một điểm.
3. Hãy dùng Mayer-Vietoris cho $\Sigma_2 = U \cup V$ để chứng minh $b_1(\Sigma_2) = 4$ và $b_2(\Sigma_2) = 1$. Bạn có thể dùng $H^2(\Sigma_2) \ne 0$ (phần 1 của @thm:drc-top-cohomology, vì $\Sigma_2$ định hướng được).
:::

::: exercise exr:drc-fixed-points {level=3}
Cho $F \colon S^n \to S^n$ là ánh xạ trơn.

1. Nếu $F(x) \ne x$ với mọi $x$, hãy chứng minh rằng $F$ đồng luân với ánh xạ xuyên tâm đối, bằng phép đồng luân dọc theo đường tròn lớn từ $F(x)$ đến $-x$. Hãy kết luận $\deg F = (-1)^{n+1}$.
2. Nếu $F(x) \ne -x$ với mọi $x$, hãy chứng minh rằng $\deg F = 1$.
3. Cho $n$ chẵn. Hãy chứng minh rằng $F$ có một điểm với $F(x) = x$ hoặc một điểm với $F(x) = -x$.
:::

::: exercise exr:drc-derham1931 {level=4 source=derham1931}
Luận án của de Rham chứng minh hai mệnh đề về một đa tạp đóng [@derham1931]. Thứ nhất, một dạng đóng có tích phân trên mọi chu trình bằng $0$ thì khớp. Thứ hai, với các số cho trước trên một cơ sở của các chu trình có số chiều $k$, tồn tại một $k$-dạng đóng có các tích phân đó.

1. Hãy chứng minh rằng hai mệnh đề này nói rằng ánh xạ de Rham @eq:drc-de-rham-map là đơn ánh và toàn ánh.
2. Trên $T^2$, hãy tìm một $1$-dạng đóng có tích phân $c_1$ trên $a$ và $c_2$ trên $b$. Hãy kiểm tra mệnh đề thứ nhất bằng @prop:drc-torus.
3. Trên $S^2$, mỗi đường cong đóng đều là biên. Hai mệnh đề nói gì về các $1$-dạng đóng trên $S^2$? Hãy chứng minh trực tiếp điều này bằng Mayer-Vietoris.
:::

::: exercise exr:drc-bott1982 {level=4 source=bott1982}
Bott và Tu chứng minh tính hữu hạn, đối ngẫu và công thức Künneth bằng một phép quy nạp duy nhất trên một phủ tốt [@bott1982, Section 5].

1. Cho $M$ có một phủ tốt hữu hạn. Hãy chứng minh rằng mỗi $H^k(M)$ có số chiều hữu hạn, bằng quy nạp theo số tập mở. Hãy dùng @eq:drc-mayer-vietoris cho $U_1 \cup \dots \cup U_{m-1}$ và $U_m$, và chứng minh rằng phần giao có một phủ tốt gồm $m - 1$ tập.
2. Cho $H^1_c(\mathbb{R})$ là các $1$-dạng đóng có giá compact trên $\mathbb{R}$, modulo các dạng $df$ với $f$ có giá compact. Hãy chứng minh rằng $\int_{\mathbb{R}}$ là một đẳng cấu $H^1_c(\mathbb{R}) \cong \mathbb{R}$.
3. Hãy giải thích vì sao $H^1_c(\mathbb{R}) \ne H^1(\mathbb{R})$, và nhóm nào trong hai nhóm đó ghép cặp với $H^0(\mathbb{R})$ như trong @eq:drc-poincare-pairing.
:::

::: exercise exr:drc-compute-betti {level=2 compute=true}
Gói `examples/G4/cohomology` tính các số Betti bằng @alg:drc-betti.

1. Hãy dựng mặt xuyến và chai Klein bằng hàm trợ giúp kiểm thử `grid` trên $3 \times 4$ ô vuông (các phép thử dùng $3 \times 3$ và $4 \times 4$), và tính các số Betti của chúng trên cả hai trường.
2. Hình bát diện có $6$ đỉnh $\pm e_1, \pm e_2, \pm e_3$ và $8$ tam giác. Hãy tính các số Betti của nó, và so sánh với các số Betti của tứ diện.
3. Hãy tính các số Betti của biên của $4$-đơn hình, một phép tam giác phân của $S^3$.
:::

::: exercise exr:drc-compute-degree {level=2 compute=true}
Hãy dùng `Degree` của @alg:drc-degree.

1. Hãy tính bậc của $z \mapsto z^2 \bar{z}$ và của $z \mapsto (z^3 - 1)/(z^2 + 4)$ tại hai giá trị chính quy, và liệt kê các nghịch ảnh cùng với dấu của chúng.
2. Cho $F(z) = z + 0.1 / \bar{z}$, một ánh xạ trơn của $S^2$ với $F(0) = \infty$. Hãy tính phép đếm có dấu tại $w = 3$, $w = 1 + 2i$ và $w = 0.5i$. Hãy giải thích ba kết quả bằng các nghịch ảnh của $\infty$.
:::

::: exercise exr:drc-lean {level=2 lean=true}
Ở bậc $0$, @prop:drc-h0 nói rằng một hàm có đạo hàm $0$ trên một tập mở liên thông là hằng. Trong Mathlib, đây là `IsOpen.is_const_of_deriv_eq_zero`. Hãy dùng nó để chứng minh mệnh đề dưới đây.

```lean
example (f : ℝ → ℝ) (s : Set ℝ) (hs : IsOpen s) (hc : IsPreconnected s)
    (hf : DifferentiableOn ℝ f s) (h0 : ∀ x ∈ s, deriv f x = 0) {x y : ℝ}
    (hx : x ∈ s) (hy : y ∈ s) : f x = f y := by
  sorry
```
:::

::: lean exr:drc-lean
:::
