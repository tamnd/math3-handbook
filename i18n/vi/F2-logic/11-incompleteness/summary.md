---
title: Tóm tắt
source: content/F2-logic/11-incompleteness/summary.md
source_hash: "92e6cf36"
translator: agent
reviewed_by: ""
---

- Một phép đánh số Gödel gán cho mỗi ký hiệu, công thức và phép suy dẫn của $\mathcal{L}_A$ một số, bằng lũy thừa của các số nguyên tố (@def:inc-godel-number). Phép mã hóa là đơn ánh (@prop:inc-coding-injective), các chương trình mã hóa và giải mã (@alg:inc-encode, @alg:inc-decode), và một chương trình kiểm tra các phép suy dẫn thông qua mã của chúng (@prop:inc-derivation-check).
- Hàm $\beta$ của Gödel mã hóa một dãy hữu hạn bằng hai số chỉ với $+$ và $\cdot$ (@def:inc-beta, @thm:inc-beta, @alg:inc-beta). Nhờ nó, các công thức định nghĩa được các hàm cho bằng đệ quy.
- Một công thức biểu diễn một hàm trong $\mathsf{Q}$ khi $\mathsf{Q}$ chứng minh mỗi giá trị của hàm đó (@def:inc-representable). Mỗi hàm tính được và mỗi tập quyết định được đều biểu diễn được (@prop:inc-representability, chỉ phát biểu, được chứng minh trong F5).
- Bổ đề đường chéo cho, với mỗi $\psi(y)$, một câu $\sigma$ với $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ (@thm:inc-diagonal).
- Chân lý trong $\mathfrak{N}$ không định nghĩa được trong $\mathfrak{N}$ (@thm:inc-tarski).
- Định lý bất toàn thứ nhất: một lý thuyết phi mâu thuẫn chứa $\mathsf{Q}$ và có tập tiên đề quyết định được thì không chứng minh được câu $G_T$ của nó, một câu đúng, và một lý thuyết $\omega$-phi mâu thuẫn như vậy thì không bác bỏ được câu đó (@thm:inc-first). Với câu Rosser, chỉ cần phi mâu thuẫn là đủ (@cor:inc-rosser).
- Định lý bất toàn thứ hai: với các điều kiện suy dẫn được (@prop:inc-derivability-conditions), một lý thuyết phi mâu thuẫn chứa $\mathsf{PA}$ và có tập tiên đề quyết định được thì không chứng minh được $\mathrm{Con}_T$ (@thm:inc-second).
- Tính khả chứng trong một lý thuyết phi mâu thuẫn chứa $\mathsf{Q}$ là không quyết định được, và tính hằng đúng logic trong $\mathcal{L}_A$ cũng vậy (@cor:inc-church).
