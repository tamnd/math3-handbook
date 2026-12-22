---
title: "Tóm tắt"
source: content/P4-stochastic-processes/13-donsker/summary.md
source_hash: "acff2512"
translator: agent
reviewed_by: ""
---

- Các phân phối trên $C[0, 1]$ là chặt khi và chỉ khi các giá trị ban đầu là chặt và các phân phối có môđun nhỏ đều (@thm:dnsk-tightness). Tính chặt cùng với sự hội tụ của các phân phối hữu hạn chiều cho sự hội tụ yếu (@prop:dnsk-fdd-tight). Điều kiện thứ hai là không đủ nếu thiếu điều kiện thứ nhất (@ex:dnsk-tent).
- Với các bước độc lập cùng phân phối có trung bình $0$ và phương sai trong $(0, \infty)$, bước ngẫu nhiên co giãn hội tụ theo phân phối tới chuyển động Brown trên $C[0, 1]$ (@thm:dnsk-donsker). Chứng minh cần một cận là $o(L^{-2})$ cho cực đại của một khối (@lem:dnsk-maximal).
- Nếu $h$ là hàm Borel và liên tục tại $B$ hầu chắc chắn, thì $h(\widetilde{W}_n) \Rightarrow h(B)$ (@cor:dnsk-functionals).
- Cực đại của bước ngẫu nhiên sau khi co giãn tiến tới $\lvert B_1 \rvert$ theo phân phối (@prop:dnsk-maximum). Phần thời gian ở trên $0$ và thời điểm của không điểm cuối cùng tiến tới luật arcsin theo phân phối (@prop:dnsk-arcsine).
- Mỗi phân phối có trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$ là phân phối của $B_\tau$, với $\tau$ là thời điểm thoát khỏi một khoảng ngẫu nhiên và $\mathbb{E}[\tau] = \sigma^2$ (@thm:dnsk-skorokhod-embedding).
- Bước ngẫu nhiên được nhúng gần với quỹ đạo Brown của nó. Điều này chứng minh lại định lý Donsker (@prop:dnsk-donsker-embedding).
- Với cùng các bước đó, hầu chắc chắn $\limsup S_n / (\sigma \sqrt{2n \log \log n}) = 1$ và $\liminf = -1$ (@thm:dnsk-hartman-wintner).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\xi_k$, $S_k$ | các bước, và bước ngẫu nhiên | @sec:dnsk-opening |
| $\widetilde{W}_n$ | bước ngẫu nhiên co giãn, một phần tử ngẫu nhiên của $C[0, 1]$ | @sec:dnsk-opening |
| $E$ | một biến có phân phối mũ với trung bình $1$ | @sec:dnsk-opening |
| $h$ | một phiếm hàm thực trên $C[0, 1]$ | @sec:dnsk-space |
| $A(x)$, $g(x)$ | thời gian ở trên $0$ và không điểm cuối cùng của một quỹ đạo $x$ | @sec:dnsk-space |
| $\omega_x(\delta)$ | môđun liên tục của quỹ đạo $x$ | @sec:dnsk-tightness |
| $u_{2k}$ | xác suất để bước ngẫu nhiên đơn giản ở tại $0$ vào thời điểm $2k$ | @sec:dnsk-uses |
| $N_n$, $L_n$ | số các giá trị dương trong $S_1, \ldots, S_n$, và bước cuối cùng chạm hoặc cắt qua $0$ | @sec:dnsk-uses |
| $(U, V)$, $\tau$ | các mức ngẫu nhiên, và thời điểm thoát khỏi $(U, V)$ | @sec:dnsk-skorokhod |
| $B^{(n)}$ | chuyển động Brown $B_{nt} / \sqrt n$ | @sec:dnsk-skorokhod |
| $\psi(t)$ | hàm $\sqrt{2 t \log \log t}$ | @sec:dnsk-lil |

Phương sai của một bước là $\sigma^2$. Tập $D_h$ các quỹ đạo mà tại đó $h$ không liên tục được định nghĩa trong @sec:dnsk-space.
