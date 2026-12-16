---
title: Tóm tắt
source: content/N3-real-analysis/14-stone-weierstrass/summary.md
source_hash: "1ad6e35b"
translator: agent
reviewed_by: ""
---

- Các nhân Landau $Q_n = c_n (1 - t^2)^n$ là các đa thức có tích phân bằng $1$, khối lượng tập trung tại $0$, với $c_n < \sqrt n$ (@lem:sw-landau-kernel). Các tích phân $\int f(x + t) Q_n(t) \, dt$ là các đa thức tiến tới $f$ đều, điều này chứng minh lại định lý Weierstrass (@thm:sw-weierstrass).
- Một đại số hàm trên một không gian mêtric compact $K$ là một không gian con tuyến tính của $C(K)$ đóng với phép nhân (@def:sw-subalgebra), và bao đóng của nó lại là một đại số (@prop:sw-closure-algebra). Một đại số trù mật thì tách điểm và không triệt tiêu tại điểm nào (@def:sw-separates-points). Một đại số như vậy nhận hai giá trị bất kỳ tại hai điểm bất kỳ (@lem:sw-two-points).
- Các đa thức $p_n$ của N1 tiến tới $\sqrt t$ đều trên $[0, 1]$ và không có hệ số tự do (@alg:sw-square-root). Vậy bao đóng của một đại số chứa $|f|$ cùng với mỗi $f$ (@prop:sw-square-root), và cùng với đó là $\max(f, g)$ và $\min(f, g)$: nó là một dàn hàm (@def:sw-lattice).
- Một dàn nhận hai giá trị bất kỳ tại hai điểm bất kỳ thì trù mật trong $C(K)$, nhờ hai lập luận compact (@thm:sw-lattice).
- Định lý Stone-Weierstrass: một đại số con của $C(K)$ tách điểm và không triệt tiêu tại điểm nào thì trù mật (@thm:sw-stone-weierstrass). Định lý cần một không gian compact (@pit:sw-compact).
- Với các hàm phức, đại số còn phải đóng với phép lấy liên hợp (@thm:sw-complex): các đa thức theo $z$ trên đường tròn đơn vị không xấp xỉ được $\bar z$. Các đa thức lượng giác (@def:sw-trigonometric-polynomial) trù mật trong các hàm liên tục có chu kỳ $2\pi$ (@cor:sw-trigonometric).
- Các ứng dụng: đa thức nhiều biến trên các tập compact của $\mathbb{R}^n$ (@cor:sw-several-variables), tổng các tích trên $K \times L$, tính khả li của $C(K)$ (@cor:sw-separable), các mômen của một hàm liên tục (@prop:sw-moments) và tổng các hàm mũ trên $[0, \infty]$.
- Xấp xỉ đều tốt nhất bậc $n$ tồn tại (@def:sw-best-approximation, @prop:sw-best-exists). Một đa thức là tốt nhất đúng khi sai số của nó dao động đều tại $n + 2$ điểm (@thm:sw-equioscillation), và dấu xen kẽ tại $n + 2$ điểm cho một cận dưới của sai số (@prop:sw-vallee-poussin).
- Các đa thức Chebyshev thỏa mãn $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial), và $2^{1-n} T_n$ là đa thức bậc $n$ có hệ số cao nhất bằng $1$ với chuẩn nhỏ nhất trên $[-1, 1]$ (@prop:sw-chebyshev-minimal). Thuật toán Remez tính xấp xỉ tốt nhất bằng các bước trao đổi tập tham chiếu (@alg:sw-remez).
