---
title: Căn của đơn vị và đa giác đều
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/index.md
source_hash: "b7c4b6a1"
translator: agent
reviewed_by: ""
---

Trên tập số thực, phương trình $x^6 = 1$ có hai nghiệm là $1$ và $-1$. Trên tập số phức, nó có sáu nghiệm. Các nghiệm này nằm trên đường tròn đơn vị, cách đều nhau, và chúng là các đỉnh của một lục giác đều (@fig:unity-opening).

::: figure fig:unity-opening {fig=s23-unity-opening width=0.5}
Sáu nghiệm của $z^6 = 1$. Mỗi nghiệm là ảnh của nghiệm đứng trước nó qua phép quay $60^\circ$ quanh $0$, và cả sáu nghiệm là các đỉnh của một lục giác đều. Chỉ có $1$ và $-1$ là số thực.
:::

Chương 9 đã cho một công thức tính lũy thừa của một số phức ở dạng lượng giác. Chương này dùng công thức đó theo chiều ngược lại để giải phương trình $z^n = w$. Các nghiệm của $z^n = 1$ là các căn bậc $n$ của đơn vị. Chúng là các đỉnh của một đa giác đều có $n$ cạnh, và tất cả đều là lũy thừa của cùng một số $\omega$. Khi đó các câu hỏi về đa giác đều trở thành các phép tính với $\omega$, và một số phép tính với $\omega$ cho ta những giá trị chính xác như $\cos 72^\circ$.

## Mục tiêu

Học xong chương này, bạn có thể:

1. tìm mọi nghiệm của $z^n = 1$ và biểu diễn chúng là các đỉnh của một đa giác đều;
2. tìm mọi căn bậc $n$ của một số phức từ dạng lượng giác của nó, và tìm các căn bậc hai của $a + bi$ từ phần thực và phần ảo;
3. giải phương trình bậc hai với hệ số phức;
4. tính tổng và tích của các căn của đơn vị, và xác định căn nào của đơn vị là nguyên thủy;
5. tính các đỉnh của một đa giác đều khi biết tâm và một đỉnh, và kiểm tra một tam giác có phải là tam giác đều hay không.

## Kiến thức cần có

Bạn cần Chương 6 đến Chương 9: [[modulus|môđun]] và [[argument|acgumen]] của một số phức, [[polar-form|dạng lượng giác]] $r(\cos\theta + i\sin\theta)$, phép nhân xem như một phép quay kèm một phép co giãn, và [[de-moivre-formula|công thức De Moivre]] $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$. Từ các tập trước, bạn cần công thức nghiệm của phương trình bậc hai, tổng và tích các nghiệm của phương trình bậc hai, và tổng của một cấp số nhân.

::: note {for=teachers}
Mục 1 giải $z^n = 1$ bằng công thức De Moivre và đặt tên cho $\omega$. Mục 2 chuyển cùng đa giác đó sang các căn bậc $n$ của một số bất kỳ, đồng thời tìm căn bậc hai dưới dạng $a + bi$ và công thức nghiệm của phương trình bậc hai trên $\mathbb{C}$. Mục 3 chứng minh rằng tổng các căn của đơn vị bằng 0 và dùng kết quả này để tính $\cos 72^\circ$. Mục 4 biến đa giác đều thành đại số. Khó khăn thường gặp là đếm số nghiệm. Người học lấy căn thực của cả hai vế và làm mất nghiệm (@pit:uni-real-root). Hoặc họ liệt kê $k = 0, 1, \dots, n$ và được một điểm hai lần (@pit:uni-count). Hãy yêu cầu cả lớp vẽ mỗi đáp số thành một đa giác: đếm sai sẽ lộ ra ngay. Chương 11 cần phân tích một đa thức thành các nhân tử $z - c$, và @exr:uni-z4-real chuẩn bị cho việc đó.
:::
