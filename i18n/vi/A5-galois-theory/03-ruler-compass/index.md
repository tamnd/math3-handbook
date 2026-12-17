---
title: Dựng hình bằng thước và compa
source: content/A5-galois-theory/03-ruler-compass/index.md
source_hash: "d976e1ad"
translator: agent
reviewed_by: ""
---

Các nhà hình học Hy Lạp để lại ba bài toán mà không ai giải được bằng thước và compa: gấp đôi khối lập phương, chia ba một góc, và cầu phương hình tròn (@fig:rcc-opening). Trong hai nghìn năm, người ta đã thử và đều thất bại. Năm 1837, Pierre Wantzel chứng minh rằng hai bài toán đầu không thể giải được, và chứng minh của ông là một phép đếm bậc của các mở rộng trường.

::: figure fig:rcc-opening {fig=a5-rcc-opening width=0.95}
Ba bài toán. Trái: một khối lập phương cạnh 1 và một khối lập phương thể tích 2, có cạnh $\sqrt[3]{2}$. Giữa: một góc $60^\circ$ và một phần ba của nó, $20^\circ$. Phải: một hình tròn bán kính 1 và một hình vuông cùng diện tích, có cạnh $\sqrt\pi$.
:::

Ý tưởng gói gọn trong một dòng. Mỗi bước dùng thước và compa giải một phương trình bậc 1 hoặc bậc 2. Vậy mọi độ dài mà ta dựng được đều nằm ở đỉnh của một tháp trường trong đó mỗi bước có bậc 2, và bậc của nó trên $\mathbb{Q}$ là một lũy thừa của 2. Số $\sqrt[3]{2}$ có bậc 3, và 3 không phải là một lũy thừa của 2.

S16, Chương 11, đã phát biểu các câu trả lời và để các chứng minh lại cho chương này. Ta chứng minh rằng các số dựng được tạo thành một trường đóng với phép khai căn bậc hai, và chúng chính là các số ở đỉnh của các tháp mở rộng bậc hai. Từ đó suy ra không thể gấp đôi khối lập phương và không thể chia ba góc $60^\circ$. Định lý Lindemann nói rằng $\pi$ là siêu việt giải quyết bài toán hình tròn, và ta phát biểu nó mà không chứng minh. Cùng phép đếm bậc đó cho biết những đa giác đều nào dựng được: không dựng được thất giác đều, và để dựng được $n$-giác đều thì $n$ phải là một lũy thừa của 2 nhân với các số nguyên tố Fermat phân biệt. Mục cuối chỉ ra chỗ mà phép đếm bậc dừng lại. Có những số bậc 4 không dựng được, và chỉ nhóm Galois của Chương 6 mới phân biệt được.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả các số dựng được như các số ở đỉnh của các tháp mở rộng bậc hai của $\mathbb{Q}$;
- chứng minh rằng một số dựng được có bậc là một lũy thừa của 2, và dùng điều đó để chỉ ra rằng một độ dài hay một góc không dựng được;
- chứng minh rằng không thể gấp đôi khối lập phương và không thể chia ba góc $60^\circ$;
- dựng ngũ giác đều từ $\cos 72^\circ = (\sqrt 5 - 1)/4$, và chứng minh rằng không dựng được thất giác đều và cửu giác đều;
- phát biểu điều kiện trên $n$ để dựng được $n$-giác đều, và nói phần nào của nó được chứng minh trong chương này.

## Kiến thức cần có

Từ S16, Chương 11, bạn cần các quy tắc dựng hình bằng thước và compa (@sec:cns-rules) và [[constructible-length|các độ dài dựng được]] (@thm:cns-field). Từ Chương 1 bạn cần [[extension-degree|bậc của mở rộng]], [[algebraic-degree|bậc của một phần tử đại số]], và công thức tháp cùng hệ quả của nó về tính chia hết của các bậc (@cor:fext-degree-divides). Từ A4, Chương 6, bạn cần phép kiểm tra cho đa thức bậc ba bất khả quy (@thm:irrt-degree-three) và tiêu chuẩn Eisenstein (@thm:irrt-eisenstein). Từ F1 bạn cần [[euler-phi|hàm phi Euler]].
