---
title: "Phân tích iđêan trong vành các số nguyên"
source: content/T2-algebraic-number-theory/03-ideal-factorization/index.md
source_hash: "525fba6f"
translator: agent
reviewed_by: ""
---

Chương 1 để lại một nghiệm chưa có lời giải thích. Phương trình $y^2 + 26 = x^3$ có nghiệm $1 + 26 = 27$, và chứng minh bằng phân tích duy nhất trong $\mathbb{Z}[\sqrt{-26}]$ không tìm ra nó. Ở đó $27$ là $3 \cdot 3 \cdot 3$ và cũng là $(1 + \sqrt{-26})(1 - \sqrt{-26})$, và không số nào trong các số này phân tích tiếp được. Nhưng hai tích đó khớp nhau ở phía sau các số. Sáu iđêan nhân với nhau thành $27$, và hai cách phân tích là hai cách gom nhóm chúng (@fig:idfn-opening).

::: figure fig:idfn-opening {fig=t2-idfn-opening width=0.8}
Số $27$ trong $\mathbb{Z}[\sqrt{-26}]$, với $\beta = 1 + \sqrt{-26}$ và $\beta' = 1 - \sqrt{-26}$. Iđêan $(27)$ có sáu nhân tử nguyên tố, $\mathfrak{q} = (3, \beta)$ và $\mathfrak{q}' = (3, \beta')$, mỗi iđêan ba lần. Các cột là các cặp $\mathfrak{q}\mathfrak{q}' = (3)$ và cho $27 = 3 \cdot 3 \cdot 3$. Các hàng là $\mathfrak{q}^3 = (\beta)$ và $\mathfrak{q}'^3 = (\beta')$, và cho $27 = \beta\beta'$.
:::

Chương này làm việc với các iđêan của vành $\mathcal{O}_K$ với mọi trường số $K$. A7 chứng minh rằng mỗi iđêan khác không là tích của các iđêan nguyên tố theo đúng một cách. Ta thêm vào một độ lớn, đó là chuẩn của một iđêan, và một cách tính toán với các iđêan như với các ma trận nguyên. Sau đó ta hỏi bao nhiêu phần của điều này trở về được với các số. Nhóm lớp cho câu trả lời, và nó chỉ ra bước nào của chứng minh cũ là sai.

## Mục tiêu

Sau chương này, bạn có thể:

- phân tích các iđêan của $\mathcal{O}_K$, và đọc tính chia hết, tổng và giao từ các số mũ;
- tính chuẩn của một iđêan từ một cơ sở, từ một phần tử sinh hoặc từ một cách phân tích;
- nhân, cộng và so sánh các iđêan như các ma trận nguyên ở dạng chuẩn Hermite;
- quyết định một iđêan của một trường bậc hai ảo có phải là iđêan chính hay không, và tìm lớp của nó;
- nói những sự kiện nào về phân tích các số còn đúng khi nhóm lớp có cấp $2$, và những sự kiện nào không còn đúng;
- giải các phương trình như $y^2 + 5 = x^3$ bằng iđêan, và chỉ ra điểm mà phương pháp dừng lại.

## Kiến thức cần có

Bạn cần [[ring-of-integers|vành các số nguyên]] với một [[integral-basis|cơ sở nguyên]] (Chương 1), và biệt thức $d_K$ (Chương 2). Chuẩn của một số lấy từ A5, và chỉ số của một nhóm con của $\mathbb{Z}^n$ như một định thức lấy từ A3 (@prop:fab-index-det). Từ A7, Chương 10, bạn cần các [[dedekind-domain|miền Dedekind]], các [[fractional-ideal|iđêan phân]] và [[ideal-class-group|nhóm lớp iđêan]]. Từ A4 bạn cần các [[quotient-ring|vành thương]] (Chương 2) và [[stacked-bases|các cơ sở xếp chồng]] (Chương 9), và từ A6 bạn cần [[hermite-normal-form|dạng chuẩn Hermite]] (Chương 4).
