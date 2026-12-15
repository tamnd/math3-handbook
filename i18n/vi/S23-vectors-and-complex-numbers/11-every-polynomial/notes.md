---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/notes.md
source_hash: "499868c4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Viète viết các phương trình với chữ cái thay cho các số đã biết, và từ “hệ số” (coefficient) bắt nguồn từ ông. Ông cũng biết các nghiệm dương của một số phương trình liên hệ với các hệ số như thế nào [@oconnor2000a]. Albert Girard tiến xa hơn trong cuốn Invention nouvelle en l'algèbre năm 1629. Ông phát biểu rằng một phương trình bậc $n$ có $n$ nghiệm, và đưa ra các hệ thức giữa nghiệm và hệ số của @thm:fta-vieta [@oconnor2010]. Girard không nói rằng các nghiệm có dạng $a + bi$. Như vậy ông để ngỏ khả năng chúng thuộc về một hệ thống số lớn hơn [@oconnor1996a].

Không phải lúc nào khẳng định này cũng được tin. Năm 1702, Leibniz cho rằng $x^4 + t^4$ không phải là tích của hai nhân tử bậc hai thực. Trong các lá thư năm 1742, Euler đã chỉ ra rằng điều đó sai [@oconnor1996a], bằng một cách phân tích giống như ở @ex:fta-leibniz.

D'Alembert là người đầu tiên thực sự cố gắng chứng minh định lý, năm 1746. Ý tưởng của ông chính là ý tưởng của @exr:fta-min-modulus, nhưng chứng minh của ông có những chỗ hổng. Euler thử chứng minh cho trường hợp hệ số thực năm 1749. Trong luận án tiến sĩ năm 1799, Gauss phê phán các chứng minh trước đó, vì chúng giả sử rằng các nghiệm tồn tại ở đâu đó rồi mới chỉ ra rằng chúng là số phức. Chứng minh năm 1799 của chính ông dùng tô pô, và theo tiêu chuẩn ngày nay nó cũng có chỗ hổng. Năm 1814, Argand công bố một chứng minh ngắn dựa trên ý tưởng của d'Alembert. Gauss đưa ra chứng minh thứ hai, đầy đủ và đúng đắn, và chứng minh thứ ba năm 1816. Năm 1849 ông đưa ra chứng minh thứ tư, một dạng mới của chứng minh đầu tiên, và cho phép hệ số phức [@oconnor1996a]. Fine và Rosenberger [@fine1997] tập hợp nhiều chứng minh trong số này với các chi tiết theo cách hiện đại.

## Đi tiếp từ đây

Tổng và tích các nghiệm của phương trình bậc hai ở S15 là trường hợp $n = 2$ của @thm:fta-vieta. Trong N2 Giải tích nhiều biến, số vòng quấn của một đường cong đóng là một tích phân, và một bài tập ở đó dùng nó để chứng minh định lý cơ bản theo cách của Mục 3. N3 Giải tích thực chứng minh rằng một hàm số liên tục trên một hình tròn đóng có giá trị nhỏ nhất. Cùng với @exr:fta-min-modulus, điều này cho một chứng minh đầy đủ. N5 Giải tích phức chứng minh rằng số vòng quấn đếm số nghiệm nằm trong một đường tròn, đó là nguyên lý acgumen, và ở đó định lý được suy ra trong vài dòng từ định lý Liouville.

Trong đại số, một hệ thống số mà trong đó mọi đa thức bậc ít nhất $1$ đều có nghiệm được gọi là đóng đại số. Định lý nói rằng $\mathbb{C}$ đóng đại số. Tập số thực thì không, và tập số phức là hệ thống số nhỏ nhất chứa tập số thực và đóng đại số.

Trong thư viện Lean của cuốn sách, định lý này là `Complex.exists_root`, và `Complex.isAlgClosed` phát biểu rằng $\mathbb{C}$ đóng đại số. Các nghiệm của một đa thức, đếm theo bội, là `Polynomial.roots`.

## Sách khác

Fine và Rosenberger [@fine1997] đưa ra các chứng minh của định lý bằng giải tích, bằng đại số và bằng tô pô. Fefferman [@fefferman1967] chứng minh bước của @exr:fta-min-modulus trong hai trang. Needham [@needham2023] minh họa lập luận về số vòng quấn bằng nhiều hình vẽ. Stillwell [@stillwell2010] kể lại lịch sử của định lý. Andreescu và Andrica [@andreescu2005] có nhiều bài toán về đa thức và nghiệm của chúng.
