---
title: "Ghi chú"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/notes.md
source_hash: "83e70585"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hệ thức $a^2 + b^2 = c^2$ cổ hơn Pythagore rất nhiều. Một tấm bảng đất sét từ thành phố Larsa, ở miền nam Iraq, ngày nay gọi là Plimpton 322 và được viết vào khoảng năm 1800 trước Công nguyên, liệt kê mười lăm dòng số ứng với các tam giác vuông [@robson2002]. Dòng đầu tiên của nó cho các số 119 và 169, và $119^2 + 120^2 = 169^2$. Những tấm bảng Babylon cổ khác tìm đường chéo của một hình vuông từ cạnh của nó, và tìm một cạnh của hình chữ nhật từ cạnh kia và đường chéo [@oconnor2000py]. Ta không biết các người chép bảng có chứng minh hay không. Các tấm bảng cho thấy những quy tắc và những bài toán đã giải, chứ không có lập luận.

Pythagore sống trên đảo Samos và ở miền nam nước Ý vào thế kỷ thứ sáu trước Công nguyên [@oconnor1999pt]. Các tác giả Hy Lạp về sau gán định lý cho ông, và Proclus kể lại câu chuyện ông đã hiến tế một con bò khi tìm ra nó [@heath1908]. Không có văn bản nào của Pythagore còn lại, và không ai biết ông đã có chứng minh nào, nếu có. Chứng minh đầu tiên mà ta có là của Euclid, Mệnh đề 47 của Quyển I bộ *Cơ sở*, viết vào khoảng năm 300 trước Công nguyên. Mệnh đề 48, mệnh đề cuối cùng của Quyển I, là định lý đảo [@heath1908]. Euclid đưa ra một chứng minh thứ hai ở Quyển VI, Mệnh đề 31, bằng các hình đồng dạng. Chứng minh đó gần với chứng minh của ta ở @sec:pyt-similar, và nó cho thấy mọi hình đồng dạng dựng trên ba cạnh, không chỉ các hình vuông, đều có cùng hệ thức.

Các văn bản Trung Hoa gọi định lý này là quy tắc *gougu* [@oconnor2003nc]. Một hình gồm bốn tam giác trong một hình vuông, gần giống @fig:pyt-garfield (b), xuất hiện trong các lời bình về *Chu bễ toán kinh* (*Zhoubi suanjing*) [@oconnor2003tc; @joyce1996i47]. Ở Ấn Độ, người ta kể rằng Bhaskara II, vào thế kỷ mười hai, đã vẽ hình của @exr:pyt-bhaskara với một chữ duy nhất “Hãy nhìn” làm chứng minh. Loomis kể lại chuyện này, như một câu chuyện [@loomis1940].

James A. Garfield công bố chứng minh của ông trên *New England Journal of Education* năm 1876, khi ông là một nghị sĩ Quốc hội. Lần xuất bản thứ hai của cuốn sách *The Pythagorean Proposition* của Elisha S. Loomis, năm 1940, tập hợp 370 chứng minh của định lý, xếp theo phương pháp [@loomis1940]. Từ đó đến nay người ta còn tìm ra nhiều chứng minh nữa.

## Đi tiếp đến đâu

Chương 8 dùng định lý cho các dây cung và tiếp tuyến của đường tròn, và Chương 10 trở lại các chứng minh bằng diện tích của chương này trên một nền móng vững chắc. Chương 12 dùng công thức khoảng cách @eq:pyt-distance cho các chứng minh bằng tọa độ. Với công thức này, điều kiện để hai đường thẳng vuông góc trở thành một điều kiện về hệ số góc của chúng.

Trong S19, các công thức của @thm:pyt-acute-obtuse trở thành định lý côsin $c^2 = a^2 + b^2 - 2ab\cos C$, đúng với mọi tam giác và chứa định lý Pythagore như trường hợp $\cos 90^\circ = 0$. Trong S23, độ dài của một vectơ $(x_1, x_2, \ldots, x_n)$ trong một không gian có số chiều bất kỳ được định nghĩa là $\sqrt{x_1^2 + x_2^2 + \cdots + x_n^2}$, theo @prop:pyt-box. Trong số học, câu hỏi về các nghiệm nguyên dương của $x^n + y^n = z^n$ với $n \ge 3$ là định lý lớn Fermat. Năm 1994, Andrew Wiles chứng minh rằng không có nghiệm nào như vậy [@wiles1995].

## Các sách khác

Kiselev [@kiselev2006] chứng minh định lý bằng tam giác đồng dạng, như ở @sec:pyt-similar. Jacobs [@jacobs2003] có nhiều ứng dụng và bài tập với tọa độ. Hadamard [@hadamard2008] đưa ra cùng lúc các hệ thức của @thm:pyt-altitude và @thm:pyt-acute-obtuse, kèm những bài tập khó hơn về các độ dài trong tam giác.
