---
title: Mở rộng Kummer và tính giải được bằng căn thức
source: content/A5-galois-theory/08-radicals/index.md
source_hash: "3af9f820"
translator: agent
reviewed_by: ""
---

Công thức nghiệm bậc hai viết các nghiệm của $x^2 + bx + c$ bằng các phép toán trường và một căn bậc hai. Vào thế kỷ mười sáu, đa thức bậc ba và đa thức bậc bốn có được các công thức cùng loại, với các căn bậc ba và căn bậc hai lồng vào nhau. Đa thức bậc năm kháng cự suốt ba trăm năm. Galois giải thích vì sao: một phương trình giải được bằng căn thức đúng khi nhóm Galois của nó giải được. A3 đã phát biểu định lý này và hứa sẽ chứng minh. Chương này giữ lời hứa đó.

Điều bất ngờ đầu tiên đến từ đa thức bậc ba $x^3 - 15x - 4$. Ba nghiệm $4$ và $-2 \pm \sqrt 3$ của nó là số thực. Thế nhưng công thức Cardano cho nghiệm 4 dưới dạng
$$ 4 = \sqrt[3]{2 + 11i} + \sqrt[3]{2 - 11i} , $$
một tổng của hai số phức $2 + i$ và $2 - i$ có phần ảo triệt tiêu nhau (@fig:kumm-opening). Bombelli phát hiện điều này năm 1572, và nó buộc các nhà toán học phải coi trọng số phức.

::: figure fig:kumm-opening {fig=a5-kumm-opening width=0.95}
Công thức Cardano cho $x^3 - 15x - 4$. Trái: đồ thị cắt trục tại $-2 - \sqrt 3$, $-2 + \sqrt 3$ và $4$. Phải: ba căn bậc ba $u$, $\omega u$, $\omega^2 u$ của $2 + 11i$ và ba căn bậc ba của $2 - 11i$ trong mặt phẳng phức, với $u = 2 + i$. Mỗi nghiệm của đa thức bậc ba là tổng của một cặp căn bậc ba liên hợp.
:::

Chương này biến các công thức thành lý thuyết trường. Lấy một căn bậc $n$ là một mở rộng trường $K(\alpha)/K$ với $\alpha^n \in K$. Khi $K$ chứa các căn bậc $n$ của đơn vị, một mở rộng như vậy có nhóm Galois cyclic, và ngược lại mọi mở rộng cyclic đều xuất hiện theo cách này. Đó là các mở rộng Kummer. Khi đó một công thức bằng căn thức là một tháp các mở rộng Kummer, và tương ứng Galois biến tháp đó thành một dây chuyền các nhóm con có các thương cyclic. Đó là một nhóm giải được.

Hai công cụ làm cho chiều ngược lại đúng. Các giải thức Lagrange dựng một căn bậc $n$ từ một mở rộng cyclic, và Định lý 90 của Hilbert mô tả các phần tử có chuẩn 1. Chương này kết thúc bằng việc đọc các công thức của Cardano và Ferrari như những bước đi xuống các dây chuyền $S_3 \supset A_3 \supset 1$ và $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$, trong đó $V_4$ là nhóm bốn Klein (A3, @def:grp-klein-four).

Trong suốt chương, các trường có đặc số 0, trừ trong @sec:kumm-hilbert90. Ở đó công thức chuẩn, Định lý 90 của Hilbert và các mở rộng Artin-Schreier đúng với mọi đặc số, và @exr:kumm-norm-f9 cùng @exr:kumm-artin-schreier-fp dùng đặc số $p$. Chữ $\omega$ luôn chỉ một căn bậc ba nguyên thủy của đơn vị, $\omega = (-1 + i\sqrt 3)/2$ trong $\mathbb{C}$.

## Mục tiêu

Sau chương này, bạn có thể:

- giải một đa thức bậc ba bằng công thức Cardano và một đa thức bậc bốn bằng phương pháp Ferrari, chọn đúng các căn;
- quyết định một mở rộng có phải là mở rộng căn hay không, và một đa thức có giải được bằng căn thức hay không;
- tính nhóm Galois của $x^n - a$, trên một trường chứa các căn bậc $n$ của đơn vị và trên $\mathbb{Q}$;
- viết một mở rộng cyclic dưới dạng $K(\sqrt[n]{a})$ nhờ một giải thức Lagrange;
- dùng Định lý 90 của Hilbert để tìm các phần tử có chuẩn 1, chẳng hạn các điểm hữu tỉ của đường tròn đơn vị;
- chứng minh tiêu chuẩn Galois theo cả hai chiều;
- ghép mỗi bước của các công thức cho đa thức bậc ba và đa thức bậc bốn với một bước trong một dây chuyền các nhóm con.

## Kiến thức cần có

Từ Chương 6, bạn cần [[galois-group|nhóm Galois]], các mở rộng Galois và các đặc trưng hóa của chúng (@thm:ftgt-galois-equiv), định lý Dedekind về [[independence-of-characters|tính độc lập của các đặc trưng]] (@thm:ftgt-dedekind) và định lý cơ bản (@thm:ftgt-fundamental). Từ Chương 1, bạn cần [[field-norm|chuẩn của mở rộng]] và [[field-trace|vết của mở rộng]] (@def:fext-norm-trace). Từ Chương 2 và Chương 4, bạn cần [[splitting-field|trường phân rã]], [[normal-closure-field|bao đóng chuẩn tắc của một mở rộng]] và sự kiện mọi mở rộng trong đặc số 0 đều tách được (@thm:sepn-char-zero). Từ A3, bạn cần [[solvable-group|nhóm giải được]] và các tính chất đóng của chúng (@thm:solv-closure), [[derived-series|dãy dẫn xuất]] và sự kiện $S_n$ giải được đúng khi $n \leq 4$ (@thm:solv-sn).
