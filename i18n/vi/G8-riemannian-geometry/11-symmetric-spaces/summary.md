---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/11-symmetric-spaces/summary.md
source_hash: "66421aaf"
translator: agent
reviewed_by: ""
---

- Một không gian đối xứng có tại mỗi điểm $p$ một phép đẳng cự $s_p$ với đạo hàm $-1$. Nó đầy đủ và thuần nhất (@thm:rsym-homogeneous). Các phép tịnh tiến trắc địa $s_{\gamma(t/2)}s_{\gamma(0)}$ của nó thực hiện phép vận chuyển song song dọc theo $\gamma$ (@prop:rsym-transvection).
- Dạng địa phương của điều kiện này là $\nabla R = 0$ (@thm:rsym-parallel-curvature). Nếu $M$ đầy đủ và đơn liên, dạng địa phương là đủ (@thm:rsym-global). Không gian thấu kính $L(5, 1)$ chỉ đối xứng địa phương (@ex:rsym-lens).
- Một nhóm Lie với một phép đối hợp và một nhóm con compact $K$ cho một không gian đối xứng $G/K$ (@thm:rsym-pair), và mỗi không gian đối xứng có dạng này (@prop:rsym-converse).
- Ta có $R(X, Y)Z = -[[X, Y], Z]$ trên $\mathfrak{p}$, và các đường trắc địa xuất phát từ $o$ là $\exp(tX)o$ (@thm:rsym-curvature). Các hệ bộ ba Lie là các không gian tiếp xúc của các đa tạp con hoàn toàn trắc địa (@prop:rsym-triple).
- Kiểu compact có độ cong $\ge 0$ và $\pi_1$ hữu hạn, còn kiểu không compact là một đa tạp Hadamard (@thm:rsym-types). Phép đối ngẫu đổi dấu của độ cong (@prop:rsym-dual). Một không gian đối xứng đơn liên là một tích của ba kiểu (@prop:rsym-splitting).
- Trong $\mathcal{P}_n$, khoảng cách là $|\log(A^{-1/2}BA^{-1/2})|$, và đường trắc địa là $A^{1/2}(A^{-1/2}BA^{-1/2})^tA^{1/2}$ (@thm:rsym-spd). Phần có định thức $1$ là $\mathrm{SL}(n, \mathbb{R})/\mathrm{SO}(n)$ (@prop:rsym-spd-one).
- Các không gian con phẳng qua $o$ là các không gian con abel của $\mathfrak{p}$ (@lem:rsym-flats). Mọi không gian con phẳng tối đại đều như nhau, và mỗi đường trắc địa nằm trong một không gian như vậy (@thm:rsym-maximal-flats). Với $\mathcal{P}_n^1$, đây là định lý phổ.
- Mỗi nhóm con compact của $\mathrm{SL}(n, \mathbb{R})$ liên hợp với một nhóm con của $\mathrm{SO}(n)$ (@cor:rsym-maximal-compact).
- Các điểm của một đa tạp Hadamard có một khối tâm $c$, và $d(x, c) \le |\operatorname{grad} f(x)|$ (@prop:rsym-mean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_p$ | phép đối xứng tại $p$ | @sec:rsym-definition |
| $\tau_t$ | phép tịnh tiến trắc địa một đoạn $t$ dọc theo một đường trắc địa | @sec:rsym-definition |
| $\mathfrak{k}$ | đại số Lie của nhóm con $K$ của một cặp đối xứng $(G, K)$ | @sec:rsym-pairs |
| $\mathfrak{p}$ | không gian riêng của phép đối hợp của một cặp đối xứng ứng với trị riêng $-1$ | @sec:rsym-pairs |
| $X^*$ | trường Killing của $X \in \mathfrak{g}$ | @sec:rsym-curvature |
| $\mathfrak{g}^*$ | đại số Lie $\mathfrak{k} \oplus i\mathfrak{p}$ của cặp đối ngẫu | @sec:rsym-duality |
| $\mathcal{P}_n$, $\mathcal{P}_n^1$ | tập các ma trận xác định dương, và tập các ma trận như vậy có định thức $1$ | @sec:rsym-spd |
| $\mathfrak{a}$ | một không gian con abel tối đại của $\mathfrak{p}$ | @sec:rsym-rank |
