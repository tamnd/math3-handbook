---
title: Tóm tắt
source: content/S21-counting-and-probability/01-multiplication-principle/summary.md
source_hash: "d8a66d1e"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, một quán cà phê có 2 món khai vị, 3 món chính và 2 món tráng miệng phục vụ $2 \cdot 3 \cdot 2 = 12$ bữa ăn. Mỗi bữa ăn là một đường đi trên một cây.
2. Hãy lập danh sách theo thứ tự từ điển. Khi đó không đối tượng nào bị thiếu và không đối tượng nào bị lặp, và danh sách cho thấy các nhóm của nó.
3. Quy tắc nhân (@thm:mpr-product): giả sử bước thứ nhất có thể làm theo $m$ cách, và với mỗi cách đó, bước thứ hai có thể làm theo $n$ cách. Khi đó hai bước có thể làm theo $mn$ cách. Điều này cũng đúng với số bước bất kỳ (@cor:mpr-steps).
4. Các phương án của một bước sau có thể thay đổi theo các bước trước, nhưng số phương án không được thay đổi. Hãy bắt đầu bằng bước có điều kiện chặt nhất.
5. Quy tắc cộng: nếu mỗi đối tượng thuộc đúng một trong nhiều nhóm, số đếm bằng tổng số phần tử của các nhóm (@thm:mpr-addition). Hãy chia một phép đếm thành các trường hợp, nhân bên trong mỗi trường hợp, rồi cộng lại.
6. Một xâu độ dài $n$ từ một tập $S$ là một danh sách gồm $n$ ký hiệu của $S$ theo thứ tự, được phép lặp. Có $k^n$ xâu như vậy khi $|S| = k$ (@thm:mpr-strings). Với 62 ký hiệu, có $62^8 \approx 2.2 \cdot 10^{14}$ mật khẩu gồm 8 ký tự.
7. Một tập hợp có $n$ phần tử có $2^n$ tập con (@thm:mpr-subsets). Chứng minh ghép mỗi tập con với một xâu gồm các chữ Y và N.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert A \rvert$ | số phần tử của một tập hữu hạn $A$ | @sec:mpr-words |
