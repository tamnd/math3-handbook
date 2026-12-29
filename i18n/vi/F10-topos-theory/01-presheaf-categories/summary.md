---
title: "Tóm tắt"
source: content/F10-topos-theory/01-presheaf-categories/summary.md
source_hash: "29257eb8"
translator: agent
reviewed_by: ""
---

- Một tiền bó trên một phạm trù nhỏ là một tập biến thiên theo các giai đoạn. Phần tử $x \cdot f$ là hạn chế của một phần tử $x$ về một giai đoạn về sau (@def:pshf-stages). Các xích, các đồ thị, và các tập với tác động của một vị nhóm hay một nhóm là các ví dụ xuyên suốt (@ex:pshf-running).
- Giới hạn và đối giới hạn được tính tại từng giai đoạn (@ex:pshf-limits), và đơn cấu, toàn cấu và ảnh cũng vậy (@prop:pshf-mono-epi). Các tiền bó con của một tiền bó tạo thành một dàn đầy đủ, và các giao hữu hạn phân phối với mọi hợp (@prop:pshf-sub-lattice). Một toàn cấu đồ thị có thể không có nghịch đảo phải (@ex:pshf-epi-graph).
- Một sàng trên $c$ là một tập các mũi tên đi vào $c$ đóng với phép hợp thành bên phải (@def:pshf-sieve). Các sàng tạo thành tiền bó $\Omega$, và $\chi_A(x)$ là sàng các mũi tên đưa $x$ vào $A$. Vậy $\Omega$ cùng $\top$ là một bộ phân loại vật con (@thm:pshf-classifier). Bổ đề Yoneda bắt buộc lựa chọn này (@prop:pshf-omega-forced).
- Một giai đoạn của xích $[n]$ có từ $2$ đến $n + 1$ giá trị chân lý, và một nhóm có $2$. Với các đồ thị, $\Omega$ có hai đỉnh và năm cạnh (@ex:pshf-omega-graph).
- Vật lũy thừa $Q^P$ có tại $c$ các ánh xạ $\mathsf{y}(c) \times P \to Q$, nên một phần tử tại một giai đoạn là một hàm cùng với tương lai của nó (@ex:pshf-exp-graph). Vật tập lũy thừa $PX = \Omega^X$ phân loại các quan hệ vào $X$ (@prop:pshf-power).
- Các tiền bó con của mỗi tiền bó tạo thành một đại số Heyting (@def:pshf-heyting-algebra, @prop:pshf-complete-heyting). Một phần tử nằm trong $A \Rightarrow B$ khi mọi hạn chế của nó mà nằm trong $A$ đều nằm trong $B$ (@prop:pshf-implication). Mọi đại số này là đại số Boole khi và chỉ khi các giai đoạn tạo thành một grupoit (@thm:pshf-boolean).
- Các tiền bó trên $P$ là các tiền bó trên phạm trù các phần tử của $P$ (@thm:pshf-slice).
- Một hàm tử $f$ giữa các phạm trù nhỏ cho ba hàm tử liên hợp $f_! \dashv f^* \dashv f_*$ (@thm:pshf-change-of-base). Với hàm tử vào phạm trù $1$, chúng là các thành phần liên thông, các tiền bó hằng và các phần tử toàn cục, $\pi_0 \dashv \Delta \dashv \Gamma$ (@prop:pshf-global).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{PSh}(\mathcal{C})$ | phạm trù các tiền bó tập hợp trên một phạm trù nhỏ $\mathcal{C}$ | @sec:pshf-varying-sets |
| $x \cdot f$ | hạn chế của một phần tử $x$ của một tiền bó theo một mũi tên $f$ | @sec:pshf-varying-sets |
| $[n]$ | xích $0 < 1 < \dots < n - 1$ xem như một phạm trù, với một mũi tên từ $d$ tới $c$ khi $d \le c$ | @sec:pshf-varying-sets |
| $\mathbb{G}$ | phạm trù có các vật $V$ và $E$ và hai mũi tên từ $V$ tới $E$, mà các tiền bó trên nó là các đồ thị có hướng | @sec:pshf-varying-sets |
| $f^*$ | kéo lùi theo $f$: của một sàng theo một mũi tên, viết $f^* S$, hoặc của một tiền bó theo một hàm tử, viết $f^* P$ | @sec:pshf-sieves |
| $\Omega$ | vật các giá trị chân lý; với các tiền bó, đó là tiền bó các sàng | @sec:pshf-sieves |
| $\top$ | giá trị chân lý “đúng”, tức ánh xạ từ $1$ vào $\Omega$ cho sàng lớn nhất tại mỗi giai đoạn | @sec:pshf-sieves |
| $\chi_A$ | ánh xạ vào $\Omega$ phân loại một vật con $A$ | @sec:pshf-sieves |
| $PX$ | vật tập lũy thừa $\Omega^X$ của một tiền bó $X$ | @sec:pshf-exponentials |
| $A \Rightarrow B$ | phép kéo theo Heyting của hai phần tử của một đại số Heyting | @sec:pshf-heyting |
| $\neg A$ | phủ định $A \Rightarrow 0$ trong một đại số Heyting | @sec:pshf-heyting |
| $f_!$ | liên hợp trái của $f^*$ với một hàm tử $f$ giữa các phạm trù nhỏ | @sec:pshf-change-of-base |
| $f_*$ | liên hợp phải của $f^*$ với một hàm tử $f$ giữa các phạm trù nhỏ | @sec:pshf-change-of-base |
| $\Delta$ | hàm tử đưa một tập tới tiền bó hằng | @sec:pshf-change-of-base |
| $\Gamma$ | hàm tử đưa một tiền bó tới tập các phần tử toàn cục của nó | @sec:pshf-change-of-base |
| $\pi_0(P)$ | tập các thành phần liên thông của một tiền bó $P$ | @sec:pshf-change-of-base |
