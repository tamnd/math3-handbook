---
title: "Bổ đề Hensel"
source: content/T5-local-fields/03-hensels-lemma/index.md
source_hash: "a875deb1"
translator: agent
reviewed_by: ""
---

Modulo $2$, đa thức $P(x) = x^3 + x^2 - 2x + 8$ bằng $x^2(x + 1)$. Vậy ở đó nó có nghiệm đơn $1$ và nghiệm kép $0$. Trong $\mathbb{Z}_2$, nó có ba nghiệm khác nhau. @fig:lhen-opening theo dõi các nghiệm này qua các lũy thừa của $2$: hai nghiệm bằng nhau modulo $2$ và tách ra modulo $4$.

::: figure fig:lhen-opening {fig=t5-lhen-opening width=0.95}
Các lớp thặng dư modulo $2, 4, 8, \dots, 256$ chứa một nghiệm của $P(x) = x^3 + x^2 - 2x + 8$ trong $\mathbb{Z}_2$. Nghiệm lẻ có lớp riêng ngay từ đầu. Hai nghiệm chẵn nằm trong cùng một lớp modulo $2$ và trong hai lớp khác nhau modulo $4$.
:::

Một phương trình đa thức trên $\mathbb{Z}_p$ có một cái bóng hữu hạn, đó là chính phương trình ấy modulo $p$. Trong nhiều trường hợp, cái bóng cho biết câu trả lời. Nếu một đa thức có một nghiệm đơn modulo $p$ thì nó có một nghiệm trong $\mathbb{Z}_p$. Chứng minh sửa lần lượt từng chữ số, và mỗi lần sửa là một phương trình tuyến tính.

Chương này đưa ý tưởng ấy đi xa hết mức có thể. Ta nâng các phép phân tích nhân tử chứ không chỉ các nghiệm, trên mọi trường đầy đủ với một giá trị tuyệt đối phi Archimedes. Ta giải nhiều phương trình với nhiều ẩn. Ta đo phần bị mất khi rút gọn của đa thức có một nghiệm bội. Cuối cùng, ta hỏi những vành nào, đầy đủ hay không, có tính chất làm cho mọi điều này đúng.

## Mục tiêu

Sau chương này bạn có thể:

- nâng một phép phân tích modulo $\pi$ thành các nhân tử nguyên tố cùng nhau lên vành $\mathcal{O}_K$, và nhìn vào hệ số đầu và hệ số cuối để biết một đa thức bất khả quy có các hệ số nguyên hay không;
- xác định những phần tử nào gần $1$ là lũy thừa bậc $m$, và tìm mọi căn của đơn vị có cấp nguyên tố cùng nhau với $p$ trong một trường địa phương;
- giải một hệ phương trình bằng phương pháp Newton, và tìm các nhân tử không nguyên tố cùng nhau modulo $\pi$;
- đếm các nghiệm của một phương trình modulo $\pi^m$ nằm trên các nghiệm trơn modulo $\pi$;
- nói vành Hensel là gì, và cho một vành Hensel không đầy đủ;
- phân tích một đa thức trên $\mathbb{Z}$ bằng một phép tính modulo một số nguyên tố.

## Kiến thức cần có

Từ Chương 1, bạn cần [[valuation-ring|vành định giá]] $\mathcal{O}_K$, iđêan tối đại $\mathfrak{m}_K$ của nó, trường thặng dư $k$ (@sec:labs-valuation) và chuẩn Gauss (@thm:labs-gauss-norm). Từ Chương 2, bạn cần [[local-field|trường địa phương]] và tính compact của $\mathcal{O}_K$ (@thm:lcmp-locally-compact). Từ T2, bạn cần [[hensel-lemma-p-adic|bổ đề Hensel cho số nguyên p-adic]] dưới dạng của @thm:padl-hensel. Từ A5, bạn cần [[resultant|kết thức]] (@def:splf-resultant) và các đa thức đối xứng.

Trong chương này, $K$ là một trường với một giá trị tuyệt đối phi Archimedes $\lvert x \rvert$, có thể là tầm thường. Ta viết $\mathcal{O}$ thay cho $\mathcal{O}_K$ và $\mathfrak{m}$ thay cho $\mathfrak{m}_K$. Dấu gạch ngang phía trên chỉ phép rút gọn modulo $\mathfrak{m}$, nên $\bar f \in k[x]$ là rút gọn của $f \in \mathcal{O}[x]$. Chuẩn Gauss $\lVert f \rVert$ là giá trị tuyệt đối lớn nhất của một hệ số của $f$. Ở đây chữ $f$ chỉ một đa thức, còn bậc thặng dư chỉ xuất hiện từ Chương 5.
