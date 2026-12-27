---
title: "Tóm tắt"
source: content/F13-proof-theory/01-hilberts-program/summary.md
source_hash: "f2fd4865"
translator: agent
reviewed_by: ""
---

- Trong một phép tính gồm tám quy tắc về tổng, ta suy dẫn được $2 + 2 = 4$ (@ex:hilp-two-plus-two, @fig:hilp-opening), và việc đếm các ký hiệu cho thấy $0 = S0$ không có phép suy dẫn nào (@prop:hilp-toy-consistent).
- Hilbert đòi hỏi một hệ hình thức cho toàn bộ toán học và một chứng minh hữu hạn luận rằng hệ ấy phi mâu thuẫn (@fig:hilp-program). Một lý thuyết phi mâu thuẫn chứa $\mathsf{Q}$ chỉ chứng minh những câu $\Pi_1$ đúng (@prop:hilp-real-statements).
- Lý thuyết $\mathsf{PRA}$ có một ký hiệu cho mỗi định nghĩa của một hàm đệ quy nguyên thủy và có quy nạp cho các công thức không có lượng từ (@def:hilp-pra). Luận đề Tait nói rằng đây là các phương pháp hữu hạn luận.
- Với mỗi hàm đệ quy nguyên thủy, $\mathsf{PRA}$ chứng minh rằng mỗi đẳng thức đúng của hàm này có một chứng minh (@thm:hilp-provable-completeness), và từ đó ta được ba điều kiện suy dẫn được trong $\mathsf{PRA}$ (@cor:hilp-derivability).
- Không lý thuyết phi mâu thuẫn nào chứa $\mathsf{PRA}$ và có tập tiên đề c.e. chứng minh được tính phi mâu thuẫn của chính nó (@thm:hilp-second, @fig:hilp-second).
- Công thức có vai trò quan trọng: với công thức khả chứng của Rosser, ngay cả $\mathsf{PRA}$ cũng chứng minh khẳng định về tính phi mâu thuẫn của $\mathsf{PA}$ (@prop:hilp-rosser-consistency).
- Một phép diễn giải của $S$ trong $T$ cho một chứng minh của $\mathrm{Con}_T \rightarrow \mathrm{Con}_S$ trong $\mathsf{PRA}$, nếu $S$ có hữu hạn tiên đề hoặc $\mathsf{PRA}$ theo dõi được các chứng minh của các tiên đề đã dịch (@thm:hilp-relative).
- Phần còn lại của chương trình Hilbert là câu hỏi những phương pháp lý tưởng nào bảo toàn trên những phương pháp hữu hạn nào (@def:hilp-conservative, @eq:hilp-remaining-question).
- Với tiên đề $\mathrm{Con}_{\mathsf{PA}}$, một số định lý của $\mathsf{PA}$ có những chứng minh ngắn hơn, và mức rút ngắn vượt mọi hàm tính được (@thm:hilp-speedup, @fig:hilp-speedup).
- Năm câu hỏi dẫn đường cho cuốn sách: tính phi mâu thuẫn, các số thứ tự, các hàm toàn phần, các mệnh đề độc lập, tính bảo toàn (@fig:hilp-questions). Một chương trình máy tính kiểm tra và tìm các phép suy dẫn (@alg:hilp-check).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{PRA}$ | số học đệ quy nguyên thủy | @sec:hilp-pra |
| $\chi_A$ | hàm có giá trị 1 khi $A$ đúng và 0 khi $A$ sai, với $A$ là công thức không có lượng từ | @sec:hilp-pra |
| $\ulcorner A \urcorner$ | mã của công thức $A$ | @sec:hilp-arithmetization |
| $\operatorname{num}$ | hàm đưa $x$ tới mã của số hạng số của $x$ | @sec:hilp-arithmetization |
| $\ulcorner A(\dot{x}) \urcorner$ | mã của $A$ với số hạng số của $x$ ở chỗ của biến | @sec:hilp-arithmetization |
| $\mathrm{Prf}_T$ | hàm của $\mathsf{PRA}$ kiểm tra các chứng minh trong lý thuyết $T$ | @sec:hilp-arithmetization |
| $A^{\circ}$ | bản dịch của công thức $A$ của $\mathsf{PRA}$ sang ngôn ngữ của $T$ | @sec:hilp-arithmetization |
| $\Box_T A$ | câu nói rằng $T$ chứng minh $A^{\circ}$ | @sec:hilp-arithmetization |
| $\mathrm{Con}_T$ | câu nói rằng $T$ phi mâu thuẫn | @sec:hilp-arithmetization |
| $\mathrm{Prov}^{R}$ | công thức khả chứng của Rosser | @sec:hilp-second |
| $A^{\iota}$ | bản dịch của $A$ bởi một phép diễn giải $\iota$ | @sec:hilp-relative |
| $\mathsf{PA}^{+}$ | lý thuyết $\mathsf{PA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$ | @sec:hilp-speedup |
| $2_k$ | tháp gồm $k$ số hai, với $2_0 = 1$ | @sec:hilp-speedup |
