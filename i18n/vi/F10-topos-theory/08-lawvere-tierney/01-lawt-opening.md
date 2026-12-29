---
title: "Lấp vào một điểm bị thiếu"
source: content/F10-topos-theory/08-lawvere-tierney/01-lawt-opening.md
source_hash: "98f9823e"
translator: agent
reviewed_by: ""
---

Lấy khoảng mở $(0, 1)$ của đường thẳng thực và bỏ đi điểm giữa của nó. Kết quả là tập mở
$$ U = (0, \tfrac12) \cup (\tfrac12, 1) . $$
Các tập mở của $\mathbb{R}$ tạo thành một đại số Heyting, và phép phủ định của đại số này gửi một tập mở $W$ đến tập mở lớn nhất không giao $W$, tức là phần trong của $\mathbb{R} \setminus W$. Ta tính hai lần, như @fig:lawt-opening cho thấy:
$$ \neg U = (-\infty, 0) \cup (1, \infty) , \qquad \neg\neg U = (0, 1) . $$
Phép phủ định thứ nhất quên điểm $\tfrac12$, vì một tập mở không giao $U$ thì cũng không thể chứa $\tfrac12$. Sau đó phép phủ định thứ hai trả lại toàn bộ khoảng. Vậy “không không” lấp vào điểm bị thiếu.

## “Không không” quên những gì

Với mỗi tập mở $W$, tập $\neg\neg W$ là phần trong của bao đóng của $W$ trong không gian. Sau đây là quy tắc mà ví dụ cho thấy. Cho $F$ là một tập đóng của không gian mà không có điểm trong nào, và cho $W$ là một tập mở. Khi đó $W \setminus F$ là tập mở, và
$$ \neg\neg (W \setminus F) = \neg\neg W . $$
Lý do như sau. Một tập mở $V$ không giao $W \setminus F$ thì có $V \cap W \subseteq F$, và $V \cap W$ là tập mở, nên $V \cap W$ là tập rỗng. Vậy $W \setminus F$ và $W$ có cùng phủ định, nên có cùng phủ định kép.

Một đoạn thẳng trong mặt phẳng là tập đóng và không có điểm trong nào. Vậy một hình bị bỏ đi một đoạn thẳng cũng tốt như toàn bộ hình, đối với mỗi câu hỏi mà $\neg\neg$ có thể hỏi. Điều này cũng đúng với mỗi tập đóng có độ đo không trên đường thẳng, vì một tập mở khác rỗng có độ dài dương.

Chiều ngược lại không đúng. Ta dựng một tập đóng $C \subseteq [0, 1]$ theo từng bước. Trước hết, bỏ đi một khoảng mở có độ dài $\tfrac14$ ở chính giữa $[0, 1]$. Ở bước $n$, bỏ đi một khoảng mở có độ dài $4^{-n}$ ở chính giữa mỗi mảnh trong $2^{n-1}$ mảnh. Tổng các độ dài đã bỏ đi là $\sum_{n \ge 1} 2^{n-1} 4^{-n} = \tfrac12$. Mỗi mảnh còn lại sau bước $n$ có độ dài nhỏ hơn $2^{-n}$, nên $C$ không chứa khoảng nào. Khi đó $W = (0, 1) \setminus C$ là tập mở và $\neg\neg W = (0, 1)$, nhưng $W$ bỏ sót một nửa độ dài của khoảng. Vậy $\neg\neg$ không nhìn thấy độ dài. Nó chỉ nhìn thấy các điểm trong.

## Ba quy tắc

Trên các tập mở của một không gian, toán tử $\neg\neg$ có ba tính chất:
$$ \neg\neg X = X , \qquad \neg\neg\neg\neg W = \neg\neg W , \qquad \neg\neg (W \cap V) = \neg\neg W \cap \neg\neg V . $$
Nó bảo toàn “đúng”, lần áp dụng thứ hai không làm gì thêm, và nó giao hoán với “và”. Nó cũng làm lớn mỗi tập: $W \subseteq \neg\neg W$. Mục 8.2 chứng minh cả bốn điều này trong mỗi đại số Heyting.

Trong một topos, các giá trị chân lý tạo thành vật $\Omega$, và một toán tử trên các giá trị chân lý là một ánh xạ $j \colon \Omega \to \Omega$. Chương này lấy ba quy tắc trên làm định nghĩa của một *tôpô Lawvere-Tierney*. Mỗi $j$ như vậy cho biết những vật con nào là “trù mật”, như $U$ trù mật trong $(0, 1)$. Nó cho một topos mới: các vật mà đối với chúng mỗi ánh xạ trên một phần trù mật mở rộng được theo đúng một cách. Với $\neg\neg$ trên các bó trên đường thẳng, topos mới này là Boole, và Mục 8.9 chỉ ra rằng nó không là topos các bó trên bất kỳ không gian nào.

Hóa ra các toán tử $j$ là dạng thứ ba của các tôpô của Chương 2. Với các tiền bó, một toán tử chính là một tôpô Grothendieck. Nhưng một toán tử nằm bên trong topos, nên nó có nghĩa trong mỗi topos, mà không cần site nào. Điều này cho phép ta nói về các phần của một topos: mỗi phần là topos các bó đối với một toán tử.

::: check chk:lawt-opening
Trong các tập mở của $\mathbb{R}$, hãy tính $\neg W$ và $\neg\neg W$ với $W = \mathbb{R} \setminus \mathbb{Z}$ và với $W = (0, 1) \cup (2, 3)$. Tập nào trong hai tập đó bằng phủ định kép của nó?
:::
