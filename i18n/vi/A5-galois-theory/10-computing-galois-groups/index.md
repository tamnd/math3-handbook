---
title: Tính nhóm Galois
source: content/A5-galois-theory/10-computing-galois-groups/index.md
source_hash: "255da3a1"
translator: agent
reviewed_by: ""
---

Định lý cơ bản biến các câu hỏi về trường thành các câu hỏi về một nhóm. Để dùng nó, ta phải biết nhóm đó. Với $x^3 - 2$ và $x^4 - 2$, Chương 6 tìm nhóm bằng tay, từ các nghiệm tường minh. Với phần lớn các đa thức, các nghiệm không có công thức như vậy, và ta cần các công cụ khác. Chương này đưa ra ba công cụ.

Công cụ thứ nhất là biệt thức. Nó là bình phương của tích các hiệu của các nghiệm, và nó nằm trong trường cơ sở. Nó là một số chính phương trong trường đó đúng khi nhóm chỉ chứa các hoán vị chẵn. Với một đa thức bậc ba, điều này quyết định mọi thứ. Với một đa thức bậc bốn, nó cần một bạn đồng hành, giải thức bậc ba, có các nghiệm là ba giá trị của $\alpha_1\alpha_2 + \alpha_3\alpha_4$.

Công cụ thứ hai là phép rút gọn modulo các số nguyên tố. Phân tích $x^5 - 4x + 2$ modulo 200 số nguyên tố đầu tiên và đếm xem mỗi mẫu bậc xuất hiện bao nhiêu lần (@fig:cgal-opening). Các tỉ lệ gần với tỉ lệ của các kiểu chu trình trong $S_5$. Định lý Dedekind giải thích vì sao mỗi mẫu là kiểu chu trình của một phần tử của nhóm, và định lý Chebotarev giải thích các tỉ lệ.

::: figure fig:cgal-opening {fig=a5-cgal-opening width=0.95}
Bậc của các nhân tử của $x^5 - 4x + 2$ modulo 200 số nguyên tố đầu tiên, bỏ $p = 2$, là số chia hết biệt thức. Cột đặc: tỉ lệ của 199 số nguyên tố có mỗi mẫu, từ $1^5$ (năm nhân tử tuyến tính) đến $5$ (bất khả quy). Cột nét đứt: tỉ lệ của các hoán vị trong $S_5$ có kiểu chu trình đó.
:::

Công cụ thứ ba là giải thức tổng quát. Một đa thức theo các nghiệm mà một nhóm con $H$ của $S_n$ giữ cố định cho một giải thức của đa thức, và một nghiệm hữu tỉ đơn của nó cho biết nhóm nằm trong một liên hợp của $H$. Với đa thức bậc năm, giải thức bậc 6 tách các nhóm giải được khỏi $A_5$ và $S_5$.

Chương này kết thúc bằng câu hỏi ngược lại. Cho một nhóm hữu hạn $G$, có một đa thức trên $\mathbb{Q}$ với nhóm $G$ không? Đây là bài toán Galois ngược. Ta chứng minh câu trả lời là có với mọi nhóm abel, nhờ các trường chia đường tròn của Chương 7, và ta điểm qua những gì đã biết ngoài trường hợp đó.

Trong suốt chương, trường cơ sở có đặc số 0, và phần lớn là $\mathbb{Q}$. Một đa thức $f$ bậc $n$ có các nghiệm $\alpha_1, \dots, \alpha_n$ trong một trường phân rã $L$, và $G = \operatorname{Gal}(f)$ tác động lên chúng như một nhóm con của $S_n$ (@def:ftgt-poly-group). Ta viết $C_n$ cho một nhóm cyclic cấp $n$.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biệt thức của một đa thức từ các nghiệm của nó, từ kết thức của $f$ và $f'$, hoặc bằng công thức cho đa thức bậc ba;
- quyết định nhóm của một đa thức bậc ba bất khả quy là $A_3$ hay $S_3$;
- quyết định nhóm của một đa thức bậc bốn bất khả quy trong số $S_4$, $A_4$, $D_4$, $C_4$ và $V_4$ nhờ giải thức bậc ba và biệt thức;
- đọc các phần tử của nhóm từ các nhân tử của $f$ modulo các số nguyên tố, và chứng minh $G = S_n$ theo cách này;
- đoán nhóm từ thống kê của các mẫu nhân tử, và nói vì sao một phỏng đoán không phải là một chứng minh;
- dựng một giải thức cho một nhóm con của $S_n$ và dùng giải thức bậc sáu của một đa thức bậc năm;
- thực hiện mọi nhóm abel hữu hạn thành một nhóm Galois trên $\mathbb{Q}$.

## Kiến thức cần có

Từ Chương 6, bạn cần [[galois-group-of-polynomial|nhóm Galois của một đa thức]], sự kiện một đa thức bất khả quy có nhóm bắc cầu (@prop:ftgt-transitive) và định lý cơ bản (@thm:ftgt-fundamental). Từ Chương 2, bạn cần [[symmetric-polynomial|các đa thức đối xứng]] (@cor:splf-symmetric-roots) và [[resultant|kết thức]] (@def:splf-resultant). Từ Chương 5, bạn cần [[frobenius-automorphism|tự đẳng cấu Frobenius]] và các quỹ đạo của nó trên các nghiệm của một đa thức (@prop:ffld-conjugates), và từ Chương 7, bạn cần các trường chia đường tròn (@thm:cycl-galois-group). Từ A3, bạn cần [[cycle-type|kiểu chu trình]] của một hoán vị (@def:alt-cycle-type), [[alternating-group|nhóm thay phiên]] (@def:alt-alternating-group), [[dihedral-group|nhóm nhị diện]] và [[klein-four-group|nhóm bốn Klein]]. Từ Chương 8, bạn cần lời giải của đa thức bậc ba (@thm:kumm-cubic), tiêu chuẩn Galois (@thm:kumm-criterion) và nhóm của $x^5 - 2$ (@prop:kumm-x5-minus-2). Từ A3, bạn cũng cần định lý Sylow thứ ba (@thm:syl-third), cấu trúc của các nhóm abel hữu hạn (@thm:fab-structure) và các lớp liên hợp của $S_n$ (@thm:alt-conjugacy). Từ A4, bạn cần [[reduction-mod-p|rút gọn modulo một số nguyên tố]] (@def:irrt-reduction), bổ đề Gauss (@thm:pring-gauss-lemma) và @cor:rcrt-f1.
