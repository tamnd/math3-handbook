---
title: Bình phương và căn bậc hai
source: content/S12-geometry-and-transformations/07-squares-and-roots/index.md
source_hash: "c9693fcd"
translator: agent
reviewed_by: ""
---

Một gia đình có một khu vườn hình vuông với diện tích 49 mét vuông. Mỗi cạnh dài bao nhiêu? Khu vườn gồm 7 hàng, mỗi hàng 7 ô vuông cạnh một mét, nên cạnh dài 7 m. Hàng xóm của họ có một khu vườn hình vuông 40 mét vuông. @fig:sqr-opening vẽ hai khu vườn theo cùng một tỉ lệ. Cạnh của khu vườn thứ hai ngắn hơn 7 m một chút, nhưng nó không bằng 6 m, vì $6 \cdot 6 = 36$. Vậy nó dài bao nhiêu?

::: figure fig:sqr-opening {fig=s12-sqr-opening width=0.7}
(a) Một hình vuông 49 mét vuông gồm 7 hàng, mỗi hàng 7 ô vuông cạnh một mét, nên cạnh của nó dài 7 m. (b) Một hình vuông 40 mét vuông có cạnh không phải là một số tự nhiên mét.
:::

Để tìm cạnh, ta phải đi ngược từ diện tích về cạnh. Bước đi ngược này có một tên gọi: căn bậc hai. Trong chương này, bạn học căn bậc hai của một số là gì, và vì sao mỗi số bằng 0 hoặc dương có đúng một căn bậc hai. Bạn cũng học cách tìm nó với bao nhiêu chữ số tùy ý. Sau đó bạn học các quy tắc mà căn bậc hai tuân theo, và một quy tắc mà chúng không tuân theo. Cuối chương, bạn đi ngược từ thể tích của một hình lập phương về cạnh của nó.

::: note {for=teachers}
Chương này cho nghĩa của $\sqrt{a}$ mà cả bộ sách dùng về sau. Căn của $a \ge 0$ là số bằng 0 hoặc dương có bình phương bằng $a$. Chương chứng minh rằng có nhiều nhất một số như vậy, vì một số lớn hơn, bằng 0 hoặc dương, có bình phương lớn hơn. Chương lấy từ hình học sự kiện có ít nhất một số như vậy: cạnh của một hình vuông có diện tích $a$. Hai lỗi thường gặp là $\sqrt{9} = \pm 3$ và $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$. Lỗi thứ ba là $\sqrt{x^2} = x$ với $x$ âm. Kodaira [@kodaira1992b] dạy căn bậc hai ở lớp 9 của chương trình Nhật Bản, với cùng các quy tắc.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính bình phương của một số âm, một phân số và một số thập phân, và giải thích vì sao không có bình phương nào âm;
- giải thích $\sqrt{a}$ nghĩa là gì, và vì sao mỗi số $a \ge 0$ có đúng một căn bậc hai;
- dùng $\sqrt{x^2} = |x|$, và giải thích vì sao $\sqrt{9}$ bằng $3$ chứ không bằng $-3$;
- tìm hai số tự nhiên mà một căn nằm giữa, và kẹp căn đó đến nhiều chữ số thập phân hơn;
- dùng các quy tắc về căn của một tích và căn của một thương, và chỉ ra rằng căn của một tổng không bằng tổng các căn;
- cho biết phương trình $x^2 = c$ có bao nhiêu nghiệm, và tìm các nghiệm đó;
- tìm cạnh của một hình lập phương từ thể tích của nó bằng căn bậc ba.

## Những gì bạn cần

Bạn cần [[power-of-number|lũy thừa]], và nhất là bình phương $x^2 = x \cdot x$ của một số. Bạn cần các [[square-number|số chính phương]] $1, 4, 9, 16, 25$ và cứ thế tiếp tục, và [[area|diện tích]] của một hình vuông. Bạn cần [[absolute-value-as-distance|giá trị tuyệt đối]] $|a|$ của một số, tức khoảng cách từ số đó đến 0 trên trục số. Cho mục cuối, bạn cần [[volume|thể tích]] của một [[cube|hình lập phương]], tức số [[unit-cube|hình lập phương đơn vị]] lấp đầy nó.
