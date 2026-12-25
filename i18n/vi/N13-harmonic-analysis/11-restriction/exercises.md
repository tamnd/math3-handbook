---
title: "Bài tập"
source: content/N13-harmonic-analysis/11-restriction/exercises.md
source_hash: "b13fe715"
translator: agent
reviewed_by: ""
---

::: exercise exr:hrs-end-points {level=1}
Cho biết đầu mút $p = \frac{2(n+1)}{n+3}$ của định lý Stein-Tomas và số mũ liên hợp của nó với $n = 5$ và $n = 7$.
:::

::: exercise exr:hrs-cap {level=1}
Cho $n = 3$ và cho $S_\delta$ là chỏm của mặt cầu đơn vị với $|\xi - e_3| \le \delta$, $0 < \delta \le 1$. Chứng minh rằng $\sigma(S_\delta) = \pi\delta^2$, và rằng $1 - \xi_3 \le \frac{\delta^2}{2}$ trên chỏm. Tính thể tích của ống $|x'| \le \frac{1}{12\delta}$, $|x_3| \le \frac{1}{6\delta^2}$ của Mục 11.3.
:::

::: exercise exr:hrs-radius {level=1}
Cho $C$ là hằng số tốt nhất trong @eq:hrs-restriction với mặt cầu đơn vị. Cho $\sigma_r$ là độ đo mặt của mặt cầu $|\xi| = r$. Chứng minh rằng hằng số tốt nhất với $\sigma_r$ là $r^{(n-1)/q - n/p'} \, C$. Với $p$ nào thì nó không phụ thuộc vào $r$ nếu $q = 2$?
:::

::: exercise exr:hrs-antipodes {level=1}
Viết ra mọi cặp $\{k, l\}$ trong số $12$ điểm nguyên trên $|k| = 5$ với $k + l = 0$. Tìm $b_m$ với $m = (8, 4)$ và với $m = (8, 6)$, nếu mọi hệ số bằng $1$.
:::

::: exercise exr:hrs-hyperplane {level=2}
Chứng minh @prop:hrs-hyperplane.
:::

::: exercise exr:hrs-tt-star {level=2}
Chứng minh @lem:hrs-tt-star.
:::

::: exercise exr:hrs-constant {level=2}
Cho $n \ge 2$. Dùng @eq:hos-sphere để chứng minh rằng thác triển $E1$ của hàm hằng $1$ trên mặt cầu đơn vị thuộc $L^q(\mathbb{R}^n)$ khi và chỉ khi $q > \frac{2n}{n-1}$.
:::

::: exercise exr:hrs-knapp {level=2}
Chứng minh @prop:hrs-knapp. Dùng một hàm $f$ sao cho $\hat f$ là tích của các hàm bướu, một hàm ở cỡ $\delta$ theo các hướng tiếp tuyến và một hàm ở cỡ $\delta^2$ theo hướng pháp tuyến.
:::

::: exercise exr:hrs-scaling {level=2}
Cho $q \in [1, \infty)$, và giả sử $\lVert u \rVert_{L^q(\mathbb{R}^{n+1})} \le C \lVert f \rVert_2$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$, trong đó $u$ là nghiệm của $\partial_t u = i\Delta u$ với $u(\cdot, 0) = f$. Chứng minh rằng $q = \frac{2(n+2)}{n}$.
:::

::: exercise exr:hrs-gaussian {level=3}
Cho $n = 1$ và $f(x) = e^{-\alpha x^2}$ với $\alpha \in \mathbb{C}$, $\operatorname{Re} \alpha > 0$. Tính cả hai vế của @eq:hrs-strichartz với $C = 1$, và chứng minh rằng tỉ số của chúng là $12^{-1/12}$ với mọi $\alpha$ như vậy.
:::

::: exercise exr:hrs-paraboloid {level=3}
Cho $S = \{(\xi, -2\pi|\xi|^2) : \xi \in \mathbb{R}^n\}$. Dùng @thm:hrs-stein-tomas cho phần của $S$ với $|\xi| \le 1$ trong $\mathbb{R}^{n+1}$ để đưa ra một chứng minh thứ hai của @thm:hrs-strichartz.
:::

::: exercise exr:hrs-cone {level=3}
Cho $S = \{\xi \in \mathbb{R}^3 : \xi_3 = |(\xi_1, \xi_2)|, \ 1 < \xi_3 < 2\}$, một mảnh của một mặt nón, và cho $\mu = \psi\sigma$ với $\psi \ge 0$ trơn, có giá compact trong $S$ và không đồng nhất bằng $0$. Chứng minh rằng $|\hat\mu(\xi)| \le C(1 + |\xi|)^{-1/2}$. Với những $p$ nào thì chứng minh của @thm:hrs-stein-tomas cho một cận từ $L^p(\mathbb{R}^3)$ đến $L^2(\mu)$?
:::

::: exercise exr:hrs-equal {level=3}
Cho $\Lambda$ là tập mọi điểm nguyên trên một đường tròn quanh $0$ có bán kính $\rho > 0$. Cho $N$ là số các điểm đó, và giả sử $N \ge 2$. Chứng minh rằng $\lVert P \rVert_4^4 = 3N^2 - 3N$ với $P = \sum_{k \in \Lambda} e^{2\pi i k \cdot x}$. Điều gì thay đổi với một đường tròn có tâm $z$ mà $2z \notin \mathbb{Z}^2$?
:::

::: exercise exr:hrs-critical {level=3}
Cho $n \ge 2$, $a \ge 0$ và $1 \le p < 2$, và giả sử $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$. Chứng minh rằng $K_a \in L^p$, và rằng $a > \frac np - \frac{n+1}{2}$. Trong phần thứ hai, tìm một cận dưới của $\int_{|x| > \varepsilon R} |K_a|^2 \, dx$ nhờ các sai phân của $m_a$ có cấp $M > a + \frac12$.
:::

::: exercise exr:hrs-foschi {level=4 source=foschi2007}
Chứng minh rằng $12^{-1/12}$ với $n = 1$ và $2^{-1/2}$ với $n = 2$ là các hằng số tốt nhất trong @eq:hrs-strichartz. Viết $u^3$ hoặc $u^2$ thành một tích phân theo các tần số. Sau đó dùng định lý Plancherel theo không gian và thời gian.
:::

::: exercise exr:hrs-carleson-sjolin {level=4 source=carlesonsjolin1972}
Cho $n = 2$. Giả sử $B_1^a$ bị chặn trên $L^4(\mathbb{R}^2)$ với mọi $a > 0$, như Carleson và Sjölin đã chứng minh. Chứng minh rằng $B_1^a$ bị chặn trên $L^p(\mathbb{R}^2)$ với mọi $1 \le p \le \infty$ và $a > \max(a(p), 0)$.
:::

::: exercise exr:hrs-compute {level=2 compute=true}
Với $1 \le M \le 10^4$ cho $N(M)$ là số điểm nguyên trên đường tròn $|k|^2 = M$. Tính $\lVert P \rVert_4^4 / \lVert P \rVert_2^4$ với mọi đường tròn này, trong đó mọi hệ số bằng $1$, và so sánh với $3 - \frac3N$. Giá trị lớn nhất là bao nhiêu, và đạt được với $M$ nào? Các hệ số khác có thể cho một giá trị lớn hơn trên một trong các đường tròn này không?
:::

::: exercise exr:hrs-lean {level=2 lean=true}
Chứng minh trong Lean rằng hai đường tròn khác nhau trong $\mathbb{R}^2$ có cùng bán kính có nhiều nhất hai điểm chung. Dùng dạng sau: nếu $k$ và $l$ nằm trên cả hai đường tròn và $k \ne l$, thì mọi điểm chung là $k$ hoặc $l$. Sau đó tính số $396$ của @ex:hrs-circle-five bằng `decide`.
:::

::: lean exr:hrs-lean
:::

## Cùng trao đổi

- Hạn chế của $\hat f$ lên một mặt cầu có nghĩa với $f \in L^p$ với một số $p > 1$, nhưng hạn chế lên một siêu phẳng thì không. Hai mặt này khác nhau ở điểm nào? Trước hết hãy trả lời bằng lời cho một mảnh nhỏ của mặt, rồi trả lời trong chứng minh.
- Chứng minh của @thm:hrs-plane và chứng minh của @thm:hrs-zygmund đều lấy một bình phương. Bằng cách này ta đạt được những số mũ nào, và vì sao trên hình xuyến phương pháp này không dùng được với $p' = 5$ dưới cùng dạng đó?
- Có người nói rằng một sóng trải rộng ra thì phải mất khối lượng. Chuẩn $\lVert u(\cdot, t) \rVert_2$ và @thm:hrs-strichartz nói gì về điều này?
