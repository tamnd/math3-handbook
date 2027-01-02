---
title: "Tóm tắt"
source: content/G11-characteristic-classes/01-classifying-spaces/summary.md
source_hash: "ad5bbdf0"
translator: agent
reviewed_by: ""
---

- Một phân thớ vectơ trên một không gian là một họ các không gian vectơ với các tầm thường hóa địa phương (@def:clsp-bundle). Các hàm tử liên tục của các không gian vectơ cho các tổng, các tích, các đối ngẫu và các phép dựng khác trên phân thớ (@prop:clsp-functors). Trên một không gian Hausdorff paracompact, mỗi phân thớ có một mêtric (@prop:clsp-metric). Trên một không gian Hausdorff compact, mỗi phân thớ là một phân thớ con của một phân thớ tầm thường (@prop:clsp-complement).
- Một đáy tốt là một không gian Hausdorff paracompact tương đương đồng luân với một phức CW (@def:clsp-base). Mỗi phức CW là một đáy tốt (@prop:clsp-cw-paracompact), và mỗi đa tạp cũng vậy (@prop:clsp-bases).
- Một phân thớ trên $X \times I$ là phân thớ kéo lùi của thu hẹp của nó lên $X \times \{ 0 \}$ (@thm:clsp-homotopy). Vậy các ánh xạ đồng luân kéo lùi một phân thớ thành các phân thớ đẳng cấu, và mỗi phân thớ trên một đáy tốt co rút được là tầm thường (@cor:clsp-homotopy-equivalence).
- Đa tạp Grassmann $\operatorname{Gr}_k(\mathbb{F}^N)$ là compact, và phân thớ tự nhiên $\gamma_k$ là một phân thớ trên nó và trên $\operatorname{Gr}_k(\mathbb{F}^\infty)$ (@prop:clsp-tautological). Các ô Schubert biến cả hai không gian thành các phức CW (@thm:clsp-schubert). Số ô có số chiều $dr$ được đếm bằng các phân hoạch của $r$ (@cor:clsp-cell-count).
- Với $X$ là Hausdorff paracompact, ánh xạ $[f] \mapsto f^* \gamma_k$ là một song ánh từ $[X, \operatorname{Gr}_k(\mathbb{F}^\infty)]$ lên $\operatorname{Vect}_k(X)$ (@thm:clsp-classification). Với $X$ compact, một số $N$ hữu hạn là đủ (@cor:clsp-compact). Các lớp đặc trưng là các lớp đối đồng điều của $\operatorname{Gr}_k$ (@prop:clsp-classes-yoneda).
- Các phân thớ phức hạng $k$ trên $S^n$ là các lớp $[S^{n-1}, \mathrm{U}(k)]$ của các hàm dán, và các phân thớ thực có định hướng là các lớp $[S^{n-1}, SO(k)]$ (@thm:clsp-clutching). Trên $S^2$, mỗi phân thớ phức có một số trong $\mathbb{Z}$, và $TS^2$ có số $2$ (@prop:clsp-over-s2).
- Mỗi phân thớ là một thớ hóa Serre (@lem:clsp-lifting-cubes), và mỗi thớ hóa có một dãy khớp dài của các nhóm đồng luân (@thm:clsp-homotopy-sequence). Mỗi ánh xạ là một thớ hóa sai khác đồng luân (@prop:clsp-path-fibration).
- Các nhóm $\pi_i(\mathrm{O}(k))$ và $\pi_i(\mathrm{U}(k))$ không thay đổi theo $k$ trong một miền ổn định (@prop:clsp-stable-groups). Một phân thớ có hạng lớn trên một phức CW có số chiều nhỏ tách ra được một phân thớ đường tầm thường (@prop:clsp-stable-range).
- Các khung $V_k(\mathbb{F}^\infty)$ tạo thành một phân thớ co rút được trên $\operatorname{Gr}_k$, nên $\pi_i(\operatorname{Gr}_k) \cong \pi_{i-1}(G(k))$ (@prop:clsp-frames). Các đa tạp Grassmann là các không gian phân loại $BO(k)$, $BSO(k)$ và $BU(k)$ (@def:clsp-classifying-space). Chỉ phát biểu: mỗi nhóm tôpô có một không gian phân loại (@prop:clsp-milnor).
- Mỗi phân thớ trên một đa tạp compact đẳng cấu với một phân thớ trơn, và hai phân thớ trơn đẳng cấu thì đẳng cấu trơn (@prop:clsp-smooth).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Gr}_k(\mathbb{F}^N)$ | đa tạp Grassmann của các phẳng có số chiều $k$ trong $\mathbb{F}^N$, kể cả khi $N = \infty$ | @sec:clsp-grassmannians |
| $\gamma_k$ | phân thớ tự nhiên trên $\operatorname{Gr}_k(\mathbb{F}^N)$ | @sec:clsp-grassmannians |
| $e(\sigma)$ | ô Schubert của các phẳng có ký hiệu $\sigma$ | @sec:clsp-grassmannians |
| $\widetilde{\operatorname{Gr}}_k$ | đa tạp Grassmann của các phẳng có định hướng có số chiều $k$ trong $\mathbb{R}^\infty$ | @sec:clsp-grassmannians |
| $\operatorname{Vect}_k(X)$ | tập các lớp đẳng cấu của các phân thớ hạng $k$ trên $X$ | @sec:clsp-homotopy |
| $E_f$ | phân thớ trên $S^n$ có hàm dán $f$ | @sec:clsp-clutching |
| $\pi_n(X, x_0)$ | nhóm đồng luân của một không gian $X$ tại điểm $x_0$ | @sec:clsp-homotopy-groups |
| $\Omega Y$ | không gian các vòng trong $Y$ tại một điểm | @sec:clsp-homotopy-groups |
| $V_k(\mathbb{F}^\infty)$ | không gian các danh sách trực chuẩn gồm $k$ vectơ trong $\mathbb{F}^\infty$ | @sec:clsp-classifying-spaces |
| $BO(k)$, $BSO(k)$, $BU(k)$ | các không gian phân loại $\operatorname{Gr}_k(\mathbb{R}^\infty)$, $\widetilde{\operatorname{Gr}}_k$ và $\operatorname{Gr}_k(\mathbb{C}^\infty)$ | @sec:clsp-classifying-spaces |
