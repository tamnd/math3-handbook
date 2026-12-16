---
title: Đáp án bài kiểm tra cột mốc
source: content/S21-counting-and-probability/99-back/02-s21-answers.md
source_hash: "cbef42ef"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:s21-milestone-check. Đáp án của bài kiểm tra “Bạn đã sẵn sàng chưa?” nằm ở cuối bài kiểm tra đó, trong @sec:s21-are-you-ready. Sau mỗi đáp án, phần trong ngoặc ghi phần của cuốn sách này cần đọc lại.

1. Mỗi ký tự trong 6 ký tự có 36 cách chọn, nên có $36^6 = 2\,176\,782\,336$ mật khẩu. Không có chữ số nào thì có $26^6 = 308\,915\,776$ mật khẩu. Có ít nhất một chữ số thì có $36^6 - 26^6 = 1\,867\,866\,560$ mật khẩu: từ tất cả các mật khẩu, ta bỏ đi các mật khẩu không có chữ số nào. (@sec:mpr-product và @sec:inx-complement.)
2. Giải nhất có 8 cách chọn, giải nhì có 7 và giải ba có 6, nên có $8 \cdot 7 \cdot 6 = 336$ cách. Ở bàn tròn, cố định chỗ ngồi của một người, rồi xếp 5 người còn lại theo thứ tự quanh bàn: $5! = 120$ cách. (@sec:pmn-some và @sec:pmn-circle.)
3. Nếu sáu chữ cái đều khác nhau, sẽ có $6! = 720$ xâu. Mỗi xâu được đếm $3!$ lần do thứ tự của ba chữ A và $2!$ lần do thứ tự của hai chữ N. Vậy có $\frac{720}{3! \cdot 2!} = \frac{720}{12} = 60$ xâu. (@sec:pmn-repeats.)
4. Có $\binom{12}{4} = 495$ ban. Có đúng 2 phụ nữ: $\binom{7}{2}\binom{5}{2} = 21 \cdot 10 = 210$. Các ban không có nam giới nào gồm 4 phụ nữ, và có $\binom{7}{4} = 35$ ban như vậy, nên $495 - 35 = 460$ ban có ít nhất một nam giới. (@sec:cmb-formula và @sec:inx-complement.)
5. Chọn 2 lá át trong 4 lá, và 3 lá còn lại trong 48 lá không phải át: $\binom{4}{2}\binom{48}{3} = 6 \cdot 17\,296 = 103\,776$ bộ. Có $\binom{52}{5} = 2\,598\,960$ bộ, nên xác suất là $\frac{103\,776}{2\,598\,960} \approx 0.040$. (@sec:cmb-mixed và @sec:eql-counting.)
6. Vẽ 10 cái kẹo thành các ngôi sao và đặt 3 vạch giữa chúng để chia thành 4 nhóm. Có $\binom{13}{3} = 286$ cách. Nếu em nào cũng được ít nhất một cái kẹo, trước hết cho mỗi em một cái, rồi chia 6 cái còn lại: $\binom{9}{3} = 84$ cách. (@sec:cmb-stars.)
7. Hàng 6 là 1, 6, 15, 20, 15, 6, 1. Cố định một người trong $n$ người. Nếu một ban gồm $k$ người có người này, thì $k - 1$ thành viên còn lại đến từ $n - 1$ người kia. Nếu không, thì cả $k$ thành viên đến từ $n - 1$ người kia. Hai loại này cho $\binom{n-1}{k-1}$ và $\binom{n-1}{k}$ ban, và mỗi ban thuộc đúng một loại. (@sec:pas-rule.)
8. Một đường đi là một xâu gồm 5 bước sang phải và 3 bước lên trên, nên có $\binom{8}{3} = 56$ đường đi. Đến $(2, 1)$ có $\binom{3}{1} = 3$ đường đi, và từ $(2, 1)$ đến $(5, 3)$ có $\binom{5}{2} = 10$ đường đi. Vậy có $3 \cdot 10 = 30$ đường đi qua $(2, 1)$. (@sec:pas-paths.)
9. Số hạng chứa $x^3$ là $\binom{7}{3}(2x)^3(-1)^4 = 35 \cdot 8x^3 = 280x^3$, nên hệ số là 280. Thay $a = b = 1$ vào $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$. Vế trái là $2^n$, còn vế phải là tổng các hệ số nhị thức. (@sec:bnt-terms và @sec:bnt-sums.)
10. Gọi $A$, $B$ và $C$ là tập các số chia hết cho 3, cho 5 và cho 7. Khi đó $|A| = 333$, $|B| = 200$, $|C| = 142$, $|A \cap B| = 66$, $|A \cap C| = 47$, $|B \cap C| = 28$ và $|A \cap B \cap C| = 9$. Theo nguyên lý bao hàm và loại trừ, $333 + 200 + 142 - 66 - 47 - 28 + 9 = 543$. (@sec:inx-three.)
11. Trong 36 kết quả, có 11 kết quả có ít nhất một mặt 6. Trong 11 kết quả này, tổng bằng 8 với $(2, 6)$ và $(6, 2)$. Vậy xác suất là $\frac{2}{11}$. (@sec:cnd-restrict và @sec:cnd-definition.)
12. $P(A \cap B) = 0.4 \cdot 0.5 = 0.2$, và $P(A \cup B) = 0.4 + 0.5 - 0.2 = 0.7$. Không: với hai biến cố rời nhau thì $P(A \cap B) = 0$, nhưng tính độc lập đòi hỏi $P(A \cap B) = 0.2$. (@sec:idp-disjoint.)
13. Hãy nghĩ đến 10 000 người. Trong số đó, 100 người bị bệnh, và 90 người bệnh có kết quả dương tính. Trong 9900 người khỏe, 5%, tức 495 người, có kết quả dương tính. Vậy $90 + 495 = 585$ người có kết quả dương tính, và 90 người trong số họ bị bệnh. Xác suất là $\frac{90}{585} = \frac{2}{13} \approx 0.15$. Công thức Bayes cho cùng kết quả: $\frac{0.01 \cdot 0.9}{0.01 \cdot 0.9 + 0.99 \cdot 0.05}$. (@sec:bay-test và @sec:bay-rule.)
14. $X$ nhận các giá trị 0, 1, 2 và 3 với các xác suất $\frac{1}{8}$, $\frac{3}{8}$, $\frac{3}{8}$ và $\frac{1}{8}$. Khi đó $E(X) = \frac{0 + 3 + 6 + 3}{8} = \frac{3}{2}$, và $\operatorname{Var}(X) = E(X^2) - E(X)^2 = \frac{0 + 3 + 12 + 9}{8} - \frac{9}{4} = \frac{3}{4}$. Mỗi lần gieo ra mặt 6 với xác suất $\frac{1}{6}$, nên theo tính tuyến tính của kỳ vọng, số lần ra mặt 6 kỳ vọng là $60 \cdot \frac{1}{6} = 10$. (@sec:rvr-distribution, @sec:rvr-linearity và @sec:rvr-spread.)
15. Số câu đúng có phân phối nhị thức với $n = 10$ và $p = \frac{1}{4}$. Vậy $P(3) = \binom{10}{3}\left(\frac{1}{4}\right)^3\left(\frac{3}{4}\right)^7 = \frac{120 \cdot 2187}{4^{10}} \approx 0.250$. Xác suất không có câu nào đúng là $\left(\frac{3}{4}\right)^{10} \approx 0.056$, nên xác suất có ít nhất một câu đúng xấp xỉ 0.944. Số câu đúng kỳ vọng là $np = 10 \cdot \frac{1}{4} = 2.5$. (@sec:bdi-formula và @sec:bdi-mean.)
