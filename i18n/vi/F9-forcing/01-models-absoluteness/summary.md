---
title: "Tóm tắt"
source: content/F9-forcing/01-models-absoluteness/summary.md
source_hash: "c837b0f5"
translator: agent
reviewed_by: ""
---

- Sự tương đối hóa $\varphi^M$ chặn mỗi lượng từ của $\varphi$ bởi $M$ (@def:absm-relativization). Với một tập $M$ và một công thức, nó trùng với quan hệ thỏa mãn trong $(M, \in)$ (@lem:absm-two-readings). Với một lớp thực sự, “$M$ là một mô hình của ZFC” là một sơ đồ.
- Giả sử một lý thuyết $T$ chứng minh được rằng một lớp $N$ khác rỗng và thỏa mỗi tiên đề của $S$. Khi đó một mâu thuẫn trong $S$ cho một mâu thuẫn trong $T$ (@thm:absm-relative-consistency).
- Trong một lớp bắc cầu, các tiên đề ngoại diên và chính quy đúng. Mỗi tiên đề khác hỏi xem một số tập nhất định có thuộc lớp đó không (@prop:absm-axiom-tests).
- Với $\kappa$ chính quy không đếm được, $H(\kappa)$ là một mô hình của ZFC không có tiên đề tập lũy thừa (@thm:absm-h-kappa). Nó là một mô hình của ZFC khi và chỉ khi $\kappa$ không đạt tới được (@prop:absm-h-kappa-power).
- Các công thức $\Delta_0$ là tuyệt đối cho các lớp bắc cầu (@thm:absm-delta-zero). Các công thức $\Sigma_1$ đi lên và các công thức $\Pi_1$ đi xuống (@cor:absm-sigma-one). Các khái niệm “là một bản số”, “không đếm được” và “là tập lũy thừa của” không tuyệt đối.
- Một phép đệ quy có bước tuyệt đối là tuyệt đối cho các mô hình bắc cầu của ZF không có tiên đề tập lũy thừa (@thm:absm-recursion). Hạng, số học số thứ tự, $V_\omega$, quan hệ thỏa mãn (@prop:absm-recursive-notions) và tính bị chặn dưới tốt (@prop:absm-well-founded) là tuyệt đối.
- Khi không có tiên đề chính quy, lớp $\mathrm{WF}$ các tập bị chặn dưới tốt thỏa mọi tiên đề của ZF (@thm:absm-wf). Vậy tiên đề chính quy phi mâu thuẫn tương đối với các tiên đề còn lại.
- Với mỗi danh sách hữu hạn các định lý của ZFC, có một mô hình bắc cầu đếm được: phản chiếu, một mô hình con đếm được, phép co (@thm:absm-ctm). Nó thiếu một số thực, và $\omega_1$ của nó đếm được (@ex:absm-two-views, @prop:absm-height).
- Với một $X \preccurlyeq H(\theta)$ đếm được, tập $X \cap \omega_1$ là một số thứ tự, và tập các số thứ tự này chứa một tập club (@prop:absm-submodels).
- Một chương trình tính giá trị của mỗi công thức trong một tập bắc cầu hữu hạn (@alg:absm-evaluate). Tầng $V_4$ có 4131 tập con bắc cầu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi^M$ | công thức với mọi lượng từ bị chặn bởi $M$ | @sec:absm-relativization |
| $\mathbf{V}$ | lớp mọi tập | @sec:absm-relativization |
| $\mathbf{Ord}$ | lớp mọi số thứ tự | @sec:absm-relativization |
| $\ulcorner \varphi \urcorner$ | mã của công thức $\varphi$ | @sec:absm-relativization |
| $\operatorname{TC}(x)$ | bao đóng bắc cầu của $x$ | @sec:absm-axioms |
| $H(\kappa)$ | tập các tập có bản số di truyền nhỏ hơn $\kappa$ | @sec:absm-axioms |
| $\mathrm{WF}$ | lớp các tập bị chặn dưới tốt | @sec:absm-well-founded-sets |
| $\omega_1^M$ | số thứ tự nhỏ nhất mà $M$ gọi là không đếm được | @sec:absm-ctm |
| $X \preccurlyeq Y$ | cấu trúc $X$ là một mô hình con sơ cấp của $Y$ | @sec:absm-elementary-submodels |
| $\delta_X$ | số thứ tự $X \cap \omega_1$ | @sec:absm-elementary-submodels |
