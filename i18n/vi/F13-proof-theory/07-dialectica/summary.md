---
title: "Tóm tắt"
source: content/F13-proof-theory/07-dialectica/summary.md
source_hash: "ef607fad"
translator: agent
reviewed_by: ""
---

- Không chương trình nào tìm được chỗ của giá trị nhỏ nhất của một hàm (@prop:dial-no-minimum), nhưng có một chương trình tìm được một chỗ đủ tốt cho một câu hỏi cho trước.
- Số học Heyting là số học Peano không có chứng minh bằng phản chứng (@def:dial-heyting-arithmetic). Phép dịch âm chuyển mỗi định lý của $\mathsf{PA}$ vào $\mathsf{HA}$, và nó bỏ mất các nhân chứng (@thm:dial-negative).
- Mỗi định lý của $\mathsf{HA}$ có số của một chương trình làm bằng chứng (@thm:dial-realizability). Vậy $\mathsf{HA}$ không chứng minh rằng mỗi chương trình dừng hoặc không dừng (@cor:dial-no-excluded-middle).
- Khi đặt $\exists y \, P$ vào chỗ của $\bot$, một chứng minh của $\neg \neg \exists y \, P$ trở thành một chứng minh của $\exists y \, P$ (@thm:dial-markov-rule). Vậy $\mathsf{PA}$ và $\mathsf{HA}$ chứng minh cùng các câu $\Pi_2$ (@thm:dial-pi2-conservation).
- Bằng chứng cũng có thể là một danh sách hạng thức của Hệ T (@thm:dial-modified). Khi đó ta có tiên đề chọn mà không mất gì, nhưng nguyên lý Markov không có bằng chứng.
- Phép diễn giải Dialectica gán cho mỗi công thức các nhân chứng và các thách thức (@def:dial-dialectica). Một nhân chứng cho $A \rightarrow B$ biến các nhân chứng của $A$ thành các nhân chứng của $B$, và biến các phản ví dụ cho $B$ thành các phản ví dụ cho $A$.
- Mỗi chứng minh cung cấp các hạng thức như vậy, và các đẳng thức của Hệ T cùng với phép quy nạp cho thấy rằng các hạng thức ấy dùng được (@thm:dial-soundness). Một phép quyết định gộp hai thách thức đối với cùng một giả thiết (@lem:dial-contraction). Vậy $\mathsf{PA}$ phi mâu thuẫn nếu các đẳng thức này phi mâu thuẫn (@cor:dial-peano).
- Các hàm của Hệ T là đúng các hàm toàn phần chứng minh được của $\mathsf{PA}$ (@thm:dial-system-t). Với từng hạng thức riêng lẻ, $\mathsf{PA}$ chứng minh rằng nó có một giá trị, nhưng không chứng minh được điều này cho mọi hạng thức cùng một lúc (@cor:dial-termination).
- Một chương trình có thể đọc ra các hạng thức từ một phép suy dẫn (@alg:dial-extract). Từ chứng minh cổ điển dùng giá trị nhỏ nhất, chương trình đọc ra một đường đi. Với một dãy giảm gồm các số từ 0 đến 1, đường đi này dẫn đến một cửa sổ lặng. Cận cho cửa sổ ấy không phụ thuộc vào dãy (@prop:dial-metastable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{HA}$, $\mathsf{PA}$ | số học Heyting, số học Peano | @sec:dial-heyting |
| $A^N$ | bản dịch âm của $A$ | @sec:dial-heyting |
| $E$ | câu “mỗi số là chẵn hoặc lẻ” | @sec:dial-heyting |
| $\varphi_e(x)$, $\langle a, b \rangle$, $(c)_0$ | giá trị của chương trình có số $e$, mã của một cặp, phần thứ nhất của cặp ấy | @sec:dial-realizability |
| $e \mathrel{\mathbf{r}} A$ | số $e$ hiện thực hóa $A$ | @sec:dial-realizability |
| $\Lambda a . \, t$ | số của một chương trình cho $a \mapsto t$ | @sec:dial-realizability |
| $H(e)$ | chương trình $e$ dừng trên đầu vào $e$ | @sec:dial-realizability |
| $A^C$ | phép dịch Friedman của $A$ với $C$ ở chỗ của $\bot$ | @sec:dial-friedman |
| $\mathsf{HA}^\omega$ | số học Heyting trong mọi kiểu hữu hạn | @sec:dial-modified |
| $0^\sigma$, $\operatorname{if}(z, a, b)$, $\chi_P$ | hằng 0 có kiểu $\sigma$, phân biệt trường hợp, hạng thức đặc trưng | @sec:dial-modified |
| $t \mathrel{\mathbf{mr}} A$ | các hạng thức $t$ hiện thực hóa cải biên $A$ | @sec:dial-modified |
| $\mathsf{AC}$, $\mathsf{IP}_{\mathrm{ef}}$, $\mathsf{IP}_\forall$, $\mathsf{MP}^\omega$ | tiên đề chọn, tính độc lập của tiền đề, nguyên lý Markov | @sec:dial-interpretation |
| $A^D$, $A_D(u, x)$ | phép diễn giải Dialectica và phần không có lượng từ của nó | @sec:dial-interpretation |
| $\mathsf{T}$ | các đẳng thức của Hệ T với phép quy nạp | @sec:dial-soundness |
| $C_\sigma(a)$ | hạng thức $a$ có kiểu $\sigma$ là tính được | @sec:dial-system-t |
