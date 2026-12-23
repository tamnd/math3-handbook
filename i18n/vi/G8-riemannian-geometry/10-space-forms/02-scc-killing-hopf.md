---
title: "Định lý Killing-Hopf"
source: content/G8-riemannian-geometry/10-space-forms/02-scc-killing-hopf.md
source_hash: "4423c744"
translator: agent
reviewed_by: ""
---

Cố định $n \ge 2$ và $k \in \mathbb{R}$. *Không gian mô hình* $M_k^n$ là mặt cầu bán kính $1/\sqrt{k}$ trong $\mathbb{R}^{n+1}$ khi $k > 0$, là không gian $\mathbb{R}^n$ khi $k = 0$, và là $\mathbb{H}^n$ với mêtric được nhân với $1/|k|$ khi $k < 0$. Nó đầy đủ và đơn liên, và có độ cong hằng $k$. Đặt $D_k = \pi/\sqrt{k}$ khi $k > 0$ và $D_k = \infty$ khi $k \le 0$. Với mỗi $p$, ánh xạ $\exp_p$ là một vi phôi từ hình cầu bán kính $D_k$ trong $T_pM_k^n$ lên $M_k^n$, hoặc lên $M_k^n$ bỏ đi điểm $-p$ khi $k > 0$.

::: definition def:scc-space-form (Dạng không gian)
Một **dạng không gian** là một đa tạp Riemann đầy đủ, liên thông, có số chiều $n \ge 2$ và có độ cong thiết diện hằng.
:::

Khi số chiều là $1$ thì không có độ cong. Một đa tạp đầy đủ, liên thông, có số chiều $1$ là một đường thẳng hoặc một đường tròn, và $\mathbb{R}$ phủ nó bằng một phép đẳng cự địa phương.

Nếu một nhóm $\Gamma$ các phép đẳng cự của $M_k^n$ có tác động là một tác động phủ, thì $M_k^n/\Gamma$ là một dạng không gian (@prop:rmet-covering-metric, @thm:hori-covering). **Định lý Killing-Hopf** nói rằng không có dạng nào khác.

::: theorem thm:scc-killing-hopf (Killing, Hopf)
Cho $M$ là một dạng không gian có số chiều $n$ và độ cong $k$.

1. Có một phép đẳng cự địa phương $F \colon M_k^n \to M$. Nó là phủ phổ dụng của $M$. Nhóm biến đổi phủ $\Gamma \cong \pi_1(M)$ của nó gồm các phép đẳng cự, và $M$ đẳng cự với $M_k^n/\Gamma$.
2. Cho $\Gamma$ và $\Gamma'$ là các nhóm các phép đẳng cự của $M_k^n$, có tác động là các tác động phủ. Khi đó $M_k^n/\Gamma$ và $M_k^n/\Gamma'$ đẳng cự với nhau khi và chỉ khi $\psi \Gamma \psi^{-1} = \Gamma'$ với một phép đẳng cự $\psi$ nào đó của $M_k^n$.
:::

*Kế hoạch cho phần 1:* trang bị cho một hình cầu trong $T_pM$ mêtric mà $\exp_p$ kéo lùi về. Hình cầu này là một bản sao của mô hình. Khi $k > 0$ nó thiếu một điểm, và một tâm thứ hai lấp chỗ trống.

::: proof
*Phần 1. Một phép đẳng cự địa phương từ một tâm.* Cho $p \in M$, và cho $B \subseteq T_pM$ là hình cầu mở bán kính $D_k$ quanh $0$. Xét một trường Jacobi dọc theo một đường trắc địa từ $p$, triệt tiêu tại $0$ và trực giao với đường trắc địa đó. Theo @prop:jac-constant, nó là $\mathrm{sn}_k(t)E(t)$. Nó không có không điểm nào với $0 < t < D_k$. Vậy $\exp_p$ là một vi phôi địa phương trên $B$ (@thm:jac-conjugate-critical), và $h = \exp_p^* g$ là một mêtric trên $B$ có độ cong hằng $k$. Các tia $t \mapsto tv$ là các đường trắc địa của $h$, vì $\exp_p \colon (B, h) \to M$ là một phép đẳng cự địa phương. Vậy ánh xạ mũ của $h$ tại $0$ là ánh xạ đồng nhất của $B$.

Cho $\bar{p} \in M_k^n$ và cho $L \colon T_pM \to T_{\bar{p}}M_k^n$ là một phép đẳng cự tuyến tính. Với mỗi $\rho < D_k$, các ánh xạ mũ của $(B, h)$ tại $0$ và của $M_k^n$ tại $\bar{p}$ là các vi phôi trên các hình cầu bán kính $\rho$. Theo @thm:jac-local-isometry, có đúng một phép đẳng cự giữa hai hình cầu này biến $0$ thành $\bar{p}$ với đạo hàm $L$. Do tính duy nhất, các phép đẳng cự này khớp với nhau với mọi $\rho < D_k$. Kết quả là một phép đẳng cự $\varphi$ từ $(B, h)$ lên $M_k^n$ khi $k \le 0$, và lên $M_k^n \setminus \{-\bar{p}\}$ khi $k > 0$. Khi đó $F = \exp_p \circ \varphi^{-1}$ là một phép đẳng cự địa phương vào $M$, với $F(\bar{p}) = p$ và $dF_{\bar{p}} = L^{-1}$.

*Điểm còn thiếu.* Cho $k > 0$, và chọn $\bar{q} \in M_k^n$ với $\bar{q} \ne \pm\bar{p}$. Phép dựng với tâm $\bar{q}$ cho một phép đẳng cự địa phương $F' \colon M_k^n \setminus \{-\bar{q}\} \to M$ với $F'(\bar{q}) = F(\bar{q})$ và $dF'_{\bar{q}} = dF_{\bar{q}}$. Một mặt cầu có số chiều $n \ge 2$ bỏ đi hai điểm vẫn liên thông. Vậy $F = F'$ trên $M_k^n \setminus \{-\bar{p}, -\bar{q}\}$ theo @thm:rgeo-isometry-rigidity. Cùng nhau, chúng xác định một phép đẳng cự địa phương trên cả mặt cầu, mà ta lại gọi là $F$.

*Thương.* Vì $M_k^n$ đầy đủ và $M$ liên thông, $F$ là một ánh xạ phủ lên $M$ (@thm:hori-covering). Không gian $M_k^n$ đơn liên, nên đây là phủ phổ dụng. Nhóm biến đổi phủ $\Gamma$ của nó đẳng cấu với $\pi_1(M)$ và tác động bắc cầu trên mỗi thớ (@thm:covr-deck-group). Theo @prop:rmet-covering-metric, các phần tử của $\Gamma$ là các phép đẳng cự. Các lá trên một tập mở liên thông được phủ đều bị hoán vị mà không lá nào cố định, nên $\Gamma$ có tác động là một tác động phủ. Ánh xạ $M_k^n/\Gamma \to M$ là song ánh và là một phép đẳng cự địa phương, nên nó là một phép đẳng cự.

*Phần 2.* Gọi $q$ và $q'$ là hai ánh xạ thương. Nếu $\psi\Gamma\psi^{-1} = \Gamma'$, thì $\psi$ biến các quỹ đạo của $\Gamma$ thành các quỹ đạo của $\Gamma'$. Vậy nó cảm sinh một song ánh giữa hai thương, và đó là một phép đẳng cự địa phương. Ngược lại, cho $f \colon M_k^n/\Gamma \to M_k^n/\Gamma'$ là một phép đẳng cự. Theo @cor:covr-simply-connected-lift, ánh xạ $f \circ q$ nâng lên được thành một ánh xạ $\psi \colon M_k^n \to M_k^n$ với $q' \circ \psi = f \circ q$. Nó là một phép đẳng cự địa phương, nên theo @thm:hori-covering nó là một ánh xạ phủ, và nó là song ánh vì $M_k^n$ đơn liên. Với $\gamma \in \Gamma$,
$$ q' \circ \psi\gamma\psi^{-1} = f \circ q \circ \gamma\psi^{-1} = f \circ q \circ \psi^{-1} = q' . $$
Vậy $\psi\gamma\psi^{-1}$ là một phép biến đổi phủ của $q'$, tức là một phần tử của $\Gamma'$. Theo cùng cách đó, $\psi^{-1}\Gamma'\psi \subseteq \Gamma$.
:::

Vậy hình học của một dạng không gian nằm trong nhóm của nó. Khi $k > 0$, đa tạp $M$ compact và $\Gamma$ hữu hạn. Khi $k \le 0$, mô hình có $K \le 0$, nên theo @cor:chad-torsion-free, mỗi phần tử của $\Gamma$ khác $1$ đều có cấp vô hạn.

::: pitfall pit:scc-conjugate (Một đẳng cấu giữa hai nhóm là không đủ)
Hai dạng không gian có cùng $k$, cùng số chiều và có nhóm đẳng cấu với nhau thì không nhất thiết đẳng cự với nhau. Hai nhóm phải liên hợp với nhau trong nhóm *mọi* phép đẳng cự của $M_k^n$. Các xuyến của dàn vuông và của dàn lục giác đều có nhóm $\mathbb{Z}^2$. Mục 10.5 cho thấy các không gian thấu kính có tính chất này.
:::

::: check chk:scc-killing-hopf
1. Chứng minh dùng việc $M$ đầy đủ ở đâu? Cho một đa tạp với $K = 0$ mà không phải là một thương của $\mathbb{R}^2$.
2. Vì sao chứng minh khi $k > 0$ cần một tâm thứ hai?
3. Những dạng không gian nào có độ cong $k > 0$ là đơn liên?
:::
