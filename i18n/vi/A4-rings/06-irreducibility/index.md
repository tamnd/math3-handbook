---
title: Các phép kiểm tra tính bất khả quy của đa thức
source: content/A4-rings/06-irreducibility/index.md
source_hash: "7105644b"
translator: agent
reviewed_by: ""
---

Chương 5 đã chứng minh rằng $\mathbb{Z}[x]$ và $\mathbb{Q}[x]$ có phân tích duy nhất, và bổ đề Gauss nối hai vành này với nhau. Nhưng chứng minh không cho ta biết cách tìm các nhân tử, hay cách chỉ ra rằng một đa thức cho trước không có nhân tử nào. Hãy xét ba đa thức bậc 4 và 5:
$$ x^4 + 4 , \qquad x^4 + 1 , \qquad x^5 - x - 1 . $$
Không đa thức nào có nghiệm hữu tỉ. Đa thức đầu tiên vẫn phân tích được, thành $x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2)$. Hai đa thức còn lại bất khả quy trên $\mathbb{Q}$, nhưng mỗi đa thức cần một lập luận khác nhau. Chương này gom các lập luận thành một bộ các phép kiểm tra (@fig:irrt-opening).

::: figure fig:irrt-opening {fig=a4-irrt-opening width=0.95}
Sơ đồ các phép kiểm tra của chương này cho một đa thức nguyên bản $f$ trong $\mathbb{Z}[x]$. Trái: các câu hỏi, từ trên xuống. Các đa thức bậc 2 và 3 chỉ cần tìm nghiệm. Tiếp theo là phép rút gọn modulo các số nguyên tố nhỏ, rồi tiêu chuẩn Eisenstein sau một phép dịch $x \mapsto x + a$, và cuối cùng là một phép tìm kiếm đầy đủ các nhân tử. Phải: bước mà ở đó mỗi đa thức trong ba đa thức mẫu nhận được câu trả lời.
:::

Phép kiểm tra thứ nhất là cũ nhất. Một đa thức bậc 2 hoặc 3 trên một trường phân tích được khi và chỉ khi nó có một nghiệm, và phép kiểm tra nghiệm hữu tỉ của Chương 5 tìm mọi nghiệm hữu tỉ. Phép kiểm tra thứ hai đọc đa thức modulo một số nguyên tố $p$. Một phân tích trên $\mathbb{Z}$ cho một phân tích modulo $p$, nên một đa thức bất khả quy modulo $p$ thì bất khả quy trên $\mathbb{Z}$. Phép kiểm tra thứ ba là tiêu chuẩn Eisenstein. Nó chỉ hỏi về tính chia hết của các hệ số cho một số nguyên tố, và với nó ta chứng minh rằng $x^n - 2$ và đa thức chia đường tròn $\Phi_p$ bất khả quy với mọi $n$ và mọi số nguyên tố $p$.

Phép kiểm tra thứ hai dẫn tới các đa thức trên trường hữu hạn $\mathbb{F}_p$. Chỉ có hữu hạn đa thức ở mỗi bậc, nên ta có thể đếm các đa thức bất khả quy. Gauss đã tìm ra số đếm từ phân tích của $x^{p^n} - x$. Sau đó $x^4 + 1$ cho thấy giới hạn của phép kiểm tra thứ hai: nó bất khả quy trên $\mathbb{Q}$, nhưng phân tích được modulo mọi số nguyên tố. Chương kết thúc với các phương pháp mà máy tính dùng để phân tích đa thức, và với một liên kết tới các đa thức chia đường tròn của T1. Một gói Go chạy các phép kiểm tra.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một đa thức bậc 2 hoặc 3 có bất khả quy trên $\mathbb{Q}$ hay trên $\mathbb{F}_p$ không, bằng cách tìm nghiệm;
- rút gọn một đa thức hệ số nguyên modulo một số nguyên tố, và dùng bậc của các nhân tử modulo nhiều số nguyên tố để chứng minh tính bất khả quy trên $\mathbb{Q}$;
- phát biểu và chứng minh tiêu chuẩn Eisenstein, và áp dụng nó sau một phép dịch $x \mapsto x + a$, chẳng hạn cho $\Phi_p$;
- chứng minh rằng $x^{p^n} - x$ là tích các đa thức monic bất khả quy trên $\mathbb{F}_p$ có bậc chia hết $n$, và đếm các đa thức này bằng công thức Gauss;
- chỉ ra rằng $x^4 + 1$ bất khả quy trên $\mathbb{Q}$ và khả quy modulo mọi số nguyên tố;
- mô tả cách các đa thức được phân tích trên $\mathbb{F}_p$ và trên $\mathbb{Z}$ trong thực tế.

## Kiến thức cần có

Từ Chương 5 bạn cần [[polynomial-ring|vành đa thức]] $R[x]$, [[polynomial-content|nội dung]] của một đa thức, [[primitive-polynomial|đa thức nguyên bản]] và [[gauss-lemma|bổ đề Gauss về đa thức]], với hệ quả của nó là một đa thức nguyên bản bất khả quy trên $\mathbb{Z}$ khi và chỉ khi nó bất khả quy trên $\mathbb{Q}$ (@prop:pring-irreducible-over-fraction-field). Từ Chương 3 bạn cần [[characteristic|đặc số]] và [[frobenius-map|ánh xạ Frobenius]], và từ Chương 2 cần [[quotient-ring|vành thương]] $F[x]/(f)$ và sự kiện rằng nó là một trường khi $f$ bất khả quy. Từ A2, Chương 5 bạn cần [[irreducible-polynomial|đa thức bất khả quy]] và phân tích duy nhất trong $F[x]$. Từ A3 bạn cần định lý Lagrange và sự kiện rằng nhóm các phần tử khác không của một trường hữu hạn là nhóm cyclic.
