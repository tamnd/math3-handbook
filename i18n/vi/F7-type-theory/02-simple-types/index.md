---
title: "Kiểu đơn giản và chứng minh chuẩn hóa của Tait"
source: content/F7-type-theory/02-simple-types/index.md
source_hash: "8bb1cadc"
translator: agent
reviewed_by: ""
---

Chương 1 kết thúc với một vấn đề. Trong phép tính không định kiểu mọi hạng thức đều có thể được áp dụng cho mọi hạng thức, kể cả cho chính nó, và vì thế một số hạng thức, như $\Omega = (\lambda x.x x)(\lambda x.x x)$, rút gọn mãi mãi. Chương này thêm các kiểu. Một kiểu nói một hạng thức có thể được áp dụng cho cái gì: một hạng thức kiểu $o \to o$ nhận một đối số kiểu $o$ và cho một giá trị kiểu $o$. Khi đó một hạng thức áp dụng $x$ cho chính nó không có kiểu nào, vì $x$ sẽ cần một kiểu $A$ đồng thời là kiểu $A \to B$ của một hàm trên $A$. @fig:stlc-opening cho thấy một hạng thức có kiểu và phép suy dẫn cho nó kiểu của nó.

::: figure fig:stlc-opening {fig=f7-stlc-opening width=1.0}
Hạng thức $\lambda f{:}o \to o.\lambda x{:}o.f(f x)$ và kiểu của nó. Trái: phép suy dẫn định kiểu; mỗi dòng là một phán đoán định kiểu, và mỗi vạch ngang là một quy tắc, với tên của quy tắc ở bên phải. Phải: cây của hạng thức, với kiểu của mỗi nút. Hai hình có cùng hình dạng: mỗi nút của cây là kết luận của một quy tắc.
:::

Chương này định nghĩa phép tính λ có kiểu đơn giản, trong đó các kiểu được dựng từ các kiểu cơ sở bằng mũi tên. Chương cũng định nghĩa phán đoán định kiểu $\Gamma \vdash M : A$, phán đoán nói rằng hạng thức $M$ có kiểu $A$ khi các biến tự do của nó có các kiểu mà $\Gamma$ liệt kê. Các kiểu được bảo toàn qua phép rút gọn β, và một hạng thức không định kiểu đóng có một kiểu thì có một kiểu chính, mà mọi kiểu của nó đều là trường hợp riêng của kiểu đó; phép hợp nhất của Robinson tính ra nó. Các định lý chính nói về tính chuẩn hóa. Mọi hạng thức có kiểu đều có một dạng chuẩn tắc, theo một chứng minh mà Turing đã viết ra, chứng minh chọn các redex theo kích thước của các kiểu của chúng. Mọi phép rút gọn của một hạng thức có kiểu đều dừng, theo phương pháp của Tait, với một vị từ trên các hạng thức cho mỗi kiểu. Mục cuối hỏi các hạng thức có kiểu tính được gì: trên các số Church, chỉ các đa thức mở rộng, một lớp hàm nhỏ. Gói Go `examples/F7/stlc` kiểm tra các hạng thức và in ra các phép suy dẫn của chúng, suy ra các kiểu chính với một nhật ký của phép hợp nhất, và chuẩn hóa các hạng thức với bậc của mỗi redex. Nhờ gói này, mọi kiểu và mọi phép rút gọn trong văn bản đều có thể được kiểm tra trên máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- viết phép suy dẫn định kiểu của một hạng thức có kiểu đơn giản, theo phong cách Church và theo phong cách Curry;
- chứng minh các tính chất cơ bản của phép định kiểu, như bổ đề sinh và tính bảo toàn kiểu qua rút gọn, bằng quy nạp trên các hạng thức và trên các phép suy dẫn;
- tìm kiểu chính của một hạng thức không định kiểu bằng các phương trình kiểu và phép hợp nhất, hoặc chỉ ra rằng nó không có kiểu;
- chứng minh tính chuẩn hóa yếu bằng bậc của các redex, và tính chuẩn hóa mạnh bằng phương pháp các hạng thức khả quy của Tait;
- tính toán với các số Church tại một kiểu đơn giản, và nói vì sao phép tính có kiểu không thể tính hàm số liền trước tại kiểu đó hay thông dịch chính nó.

## Kiến thức cần có

Bạn cần Chương 1: các λ-hạng thức thuần, phép thế (@def:ulc-substitution), phép rút gọn β (@def:ulc-beta-eta), và các hạng thức chuẩn hóa yếu và chuẩn hóa mạnh (@def:ulc-normalizing). Từ F2 bạn cần [[induction-on-formulas|quy nạp theo công thức]], vì các kiểu được dựng như các công thức và các chứng minh đi bằng quy nạp trên các kiểu. Từ F4 bạn cần các kiểu hàm của Lean (@def:typ-function-type) và bộ kiểm tra kiểu của @alg:typ-type-check, mà chương này đọc như một tập quy tắc.
