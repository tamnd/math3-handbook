---
title: "Tóm tắt"
source: content/G26-convex-geometry/11-minkowski-problem/summary.md
source_hash: "62b0f87c"
translator: agent
reviewed_by: ""
---

- Độ đo diện tích mặt $S_K$ có khối lượng $S(K)$, cho $\operatorname{vol}(K) = \frac1n \int h_K \, dS_K$, có trọng tâm $0$, và cho diện tích các bóng của $K$ (@prop:mnkp-area-measure).
- Hai vật thể có điểm trong và có cùng độ đo là ảnh tịnh tiến của nhau (@thm:mnkp-uniqueness). Vậy các phép đối xứng của $S_K$ là các phép đối xứng của $K$, và $K$ có tâm đối xứng khi và chỉ khi $S_K$ chẵn (@cor:mnkp-symmetry).
- Cho các vectơ đơn vị đôi một khác nhau sinh ra không gian và các số $a_i > 0$ thỏa mãn $\sum a_i u_i = 0$. Khi đó chúng là các pháp tuyến và diện tích của các mặt tối đa của đúng một đa diện lồi, sai khác một phép tịnh tiến (@thm:mnkp-polytopes). Chứng minh tìm giá trị lớn nhất của thể tích $V(h)$, mà các đạo hàm riêng là diện tích các mặt tối đa (@lem:mnkp-volume-derivative).
- Một độ đo Borel hữu hạn là $S_K$ của một vật thể $K$ có điểm trong khi và chỉ khi trọng tâm của nó là $0$ và nó không tập trung trên một mặt cầu con lớn nào (@thm:mnkp-general).
- Tổng Blaschke thỏa mãn $S_{K \# L} = S_K + S_L$ (@def:mnkp-blaschke-sum), và $\operatorname{vol}^{(n-1)/n}$ trên cộng tính đối với tổng này (@thm:mnkp-kneser-suss).
- Các đa thức chẵn là các biến đổi cosin (@prop:mnkp-even-polynomials), và biến đổi cosin là đơn ánh trên các độ đo chẵn (@thm:mnkp-cosine). Các zonoid là các vật thể có hàm tựa bằng một hàm tuyến tính cộng với biến đổi cosin của một độ đo chẵn (@thm:mnkp-zonoid).
- Vật thể hình chiếu $\Pi K$ có hàm tựa trên mặt cầu bằng diện tích các bóng của $K$ (@prop:mnkp-projection-body). Hai vật thể có điểm trong, có tâm đối xứng và có cùng diện tích các bóng là ảnh tịnh tiến của nhau (@thm:mnkp-alexandrov).
- Nếu $h_K$ thuộc lớp $C^2$ và $H_K(u)$ xác định dương, thì $S_K$ có mật độ $1/\kappa$, nghịch đảo của độ cong Gauss tại điểm có pháp tuyến $u$ (@prop:mnkp-gauss-curvature). Một định lý của Cheng và Yau cho tính chính quy của nghiệm (@thm:mnkp-regularity, phát biểu không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(h)$ | đa diện lồi $\{ x : \langle x, u_i \rangle \le h_i \}$ với các pháp tuyến $u_i$ cho trước | @sec:mnkp-polytopes |
| $V(h)$ | thể tích của $P(h)$ | @sec:mnkp-polytopes |
| $f_i(h)$ | diện tích của $P(h) \cap \{ x : \langle x, u_i \rangle = h_i \}$ | @sec:mnkp-polytopes |
| $K \# L$ | tổng Blaschke của $K$ và $L$ | @sec:mnkp-general |
| $C\mu$ | biến đổi cosin của một độ đo $\mu$ trên $S^{n-1}$ | @sec:mnkp-cosine |
| $\Pi K$ | vật thể hình chiếu của $K$ | @sec:mnkp-projections |
| $\kappa(x)$ | độ cong Gauss của $\partial K$ tại $x$ | @sec:mnkp-smooth |
| $S_p(K, \cdot)$ | độ đo diện tích mặt $L_p$, có mật độ $h_K^{1-p}$ đối với $S_K$ | @sec:mnkp-smooth |
| $V_K$ | độ đo thể tích nón $\frac1n S_0(K, \cdot)$ | @sec:mnkp-smooth |
