---
title: "Quá trình Gauss trong P4"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/10-gcp-link.md
source_hash: "6e0d34c0"
translator: agent
reviewed_by: ""
---

## Cận trên đúng của chuyển động Brown phân thứ {#sec:gcp-p4-link link=P4}

Cuốn P4 chứng tỏ rằng mỗi hàm hiệp phương sai là hàm hiệp phương sai của một quá trình Gauss nào đó (@thm:gpr-existence), và nghiên cứu các quỹ đạo của những quá trình như vậy. Các định lý so sánh của chương này chỉ cần mêtric chính tắc.

Một chuyển động Brown phân thứ với chỉ số Hurst $H$ có $d(s, t) = \lvert s - t \rvert^H$ (@prop:gpr-fbm). Với $s, t \in [0, 1]$, số này giảm khi $H$ tăng. Vậy theo @thm:gcp-sudakov-fernique, kỳ vọng của cận trên đúng trên $[0, 1]$ giảm khi $H$ tăng. Với $H = \frac12$, quá trình này là chuyển động Brown. Theo nguyên lý phản xạ, cận trên đúng của chuyển động Brown có cùng phân phối với $\lvert g_1 \rvert$ (@cor:ctm-maximum), và kỳ vọng là $\sqrt{2/\pi} = 0.798$. Quá trình $t \mapsto t g_1$ có $d(s, t) = \lvert s - t \rvert$, và cận trên đúng có kỳ vọng $1/\sqrt{2\pi} = 0.399$. Số này là một cận dưới với mọi $H < 1$.
