---
title: Ghi chú
source: content/A4-rings/03-domains-fractions/notes.md
source_hash: "2891622a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quy tắc $(a + b)^p \equiv a^p + b^p$ modulo một số nguyên tố $p$ đã có từ lâu. Gauss chứng minh ở mục 51 của *Disquisitiones Arithmeticae* rằng $(a + b + c + \cdots)^p \equiv a^p + b^p + c^p + \cdots \pmod p$, và ông suy ra định lý Fermat từ đó [@gauss1801]. @exr:idom-gauss-fermat đi theo chứng minh của ông. Ánh xạ Frobenius của @sec:idom-frobenius chính là quy tắc đó, được đọc như một đồng cấu vành.

Chuẩn của $a + b\sqrt d$ còn cổ hơn nữa. Brahmagupta đã biết đẳng thức của @exr:idom-norm-mult vào thế kỷ thứ bảy, và ông dùng nó để tạo các nghiệm mới của $x^2 - dy^2 = \pm 1$ từ các nghiệm cũ. Fermat đặt trường hợp $d = 61$ thành một thách đố vào năm 1657, và Lagrange đưa ra chứng minh được công bố đầu tiên rằng nghiệm luôn tồn tại [@lenstra2002]. Theo ngôn ngữ của chương này, đây là các câu hỏi về các phần tử khả nghịch của $\mathbb{Z}[\sqrt d]$.

Các vành số nguyên đại số như $\mathbb{Z}[\sqrt{-5}]$ ra đời từ lý thuyết số ở thế kỷ mười chín. Kummer phát hiện rằng tính duy nhất của phân tích thành nhân tử không đúng trong một số vành như vậy, và ông khôi phục nó bằng các số lý tưởng của mình. Dedekind thay các số lý tưởng bằng các iđêan [@kleiner1998]. Ví dụ mở đầu $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ là trường hợp đầu tiên quen thuộc.

Steinitz viết lý thuyết trừu tượng đầu tiên về trường vào năm 1910 [@steinitz1910]. Ông định nghĩa đặc số và trường nguyên tố, và chứng minh rằng mọi trường đều chứa hoặc $\mathbb{Q}$ hoặc một $\mathbb{F}_p$ nào đó.

## Đi tiếp từ đây

Chương 4 hỏi khi nào một phần tử của một miền nguyên phân tích thành tích các phần tử nguyên tố theo chỉ một cách. Chương đó dùng chuẩn và gói `quadint` để chứng minh rằng $\mathbb{Z}[i]$ có phân tích duy nhất còn $\mathbb{Z}[\sqrt{-5}]$ thì không. Chương 5 chứng minh bổ đề Gauss, so sánh phân tích thành nhân tử trong $R[x]$ và trong $(\operatorname{Frac} R)[x]$. Vậy trường các thương của chương này là công cụ chuyển một bài toán từ $\mathbb{Z}[x]$ sang $\mathbb{Q}[x]$.

Ánh xạ Frobenius trở lại trong A5. Ở đó nó là một tự đẳng cấu của mọi trường hữu hạn, và nó sinh ra nhóm Galois của $\mathbb{F}_{p^n}$ trên $\mathbb{F}_p$. Các vành các thương của @sec:idom-localization là khởi đầu của phép địa phương hóa, mà A7 phát triển cho mọi vành giao hoán và cho các môđun.

## Sách khác

[@dummitfoote2004, Section 7.5] dựng các vành các thương $D^{-1}R$ cho một vành giao hoán $R$ và một tập nhân $D$ gồm các phần tử không phải ước của không, và chứng minh tính chất phổ dụng mà @exr:idom-universal-localization yêu cầu. Trường các thương của một miền nguyên là ví dụ chính của sách. [@dummitfoote2004, Section 7.1] định nghĩa miền nguyên và chứng minh rằng một miền nguyên hữu hạn là một trường.
