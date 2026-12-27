---
title: "Bài toán Riemann-Hilbert vô hướng"
source: content/N24-integral-equations/08-riemann-hilbert/index.md
source_hash: "3adbc70c"
translator: agent
reviewed_by: ""
---

Hãy tìm một hàm $\Phi$ chỉnh hình ở phía trong và ở phía ngoài đường tròn đơn vị, bị chặn ở vô cực, và thỏa mãn
$$ \Phi^+(t) = \frac{2t - 1}{t + 3} \, \Phi^-(t) \qquad (|t| = 1) , $$
trong đó $\Phi^+$ và $\Phi^-$ là các giới hạn từ phía trong và từ phía ngoài. Một nghiệm là $\Phi(z) = \frac{2}{z + 3}$ ở phía trong và $\Phi(z) = \frac{2}{2z - 1}$ ở phía ngoài. Một nghiệm khác là $z$ nhân với hàm này. Mọi nghiệm đều là tổ hợp của hai nghiệm ấy. Nếu ta chia cho $t$ và viết $\frac{2t - 1}{t(t + 3)}$ trong phương trình, thì chỉ còn một nghiệm, sai khác một thừa số hằng. Nếu ta chia cho $t^2$, thì chỉ còn lại $\Phi = 0$.

Vì sao số nghiệm độc lập lần lượt là 2, 1 và 0? Chương này tìm câu trả lời cho mỗi đường cong và mỗi hệ số $G$ thay cho $\frac{2t - 1}{t + 3}$. Số nghiệm chỉ phụ thuộc vào việc $G(t)$ quay quanh 0 bao nhiêu lần khi $t$ chạy một vòng trên đường cong.

::: figure fig:rhpr-setup {fig=n24-rhpr-setup width=0.72}
Bài toán Riemann-Hilbert. Ở mỗi phía của đường cong $\Gamma$ có một hàm chỉnh hình. Tại mỗi điểm $t$ của đường cong, các giới hạn từ hai phía liên hệ với nhau qua phương trình đã cho. Miền trong $D$ ở bên trái đường cong.
:::

Trong Chương 6, hiệu $\Phi^+ - \Phi^-$ được cho trước, và tích phân Cauchy giải bài toán. Bây giờ thương được cho trước. Lôgarit biến thương thành hiệu, nhưng chỉ khi $G$ có một lôgarit liên tục trên đường cong. Số vòng quấn của $G$ cho biết có một lôgarit như thế hay không. Nếu không có, thì một lũy thừa của $z$ khắc phục được điều đó, và số mũ của lũy thừa này đếm số nghiệm.

Phương trình tích phân kỳ dị $a\varphi + bS\varphi = f$ là cùng bài toán ấy ở một dạng khác, nên ta có thể giải nó trọn vẹn. Sau đó ta đi theo bốn hướng. Hướng thứ nhất là các cung. Hướng thứ hai là một bài toán của Hilbert, trong đó một tổ hợp của phần thực và phần ảo được cho trước trên biên. Hướng thứ ba là các hệ, và hướng thứ tư là các hệ số gần 1.

## Mục tiêu

Sau chương này bạn có thể:

- tìm chỉ số của một hệ số bằng tay và bằng một chương trình;
- tính nghiệm chính tắc bằng cách đọc các nhân tử, bằng một tích phân Cauchy, hoặc bằng một phép biến đổi Fourier nhanh;
- nói được một bài toán có bao nhiêu nghiệm, và vế phải phải thỏa mãn những điều kiện nào;
- giải phương trình $a\varphi + bS\varphi = f$ trên một đường cong kín ở dạng đóng;
- chọn một lớp nghiệm theo dáng điệu ở các đầu mút của một cung, và cho biết chỉ số của lớp đó;
- giải bài toán biên Hilbert trong hình tròn, với cách đếm trên trường số thực;
- phân tích một hàm ma trận cỡ nhỏ thành nhân tử, và giải thích vì sao các chỉ số riêng của nó không ổn định;
- giải một bài toán có hệ số gần ma trận đơn vị bằng một chuỗi Neumann, với một cận cho sai số.

## Kiến thức cần có

Chương này dựa trên Chương 6. Bạn cần lớp $C^\alpha(\Gamma)$ (@def:plem-hoelder), các công thức bước nhảy (@thm:plem-sokhotski-plemelj), định lý Privalov (@thm:plem-privalov) và cách mô tả các giá trị biên (@thm:plem-boundary-values). Bạn cũng cần phép dán dọc theo một đường cong (@lem:plem-glue) và các tích phân Cauchy trên một cung (@prop:plem-ends).

Từ N5 bạn cần định lý Liouville cho đa thức (@prop:cif-polynomial-growth), điểm kỳ dị bỏ được (@thm:laur-riemann-removable) và nguyên lý acgumen (@thm:argp-argument-principle). Từ N2 bạn cần số vòng quấn (@def:winding-number). Từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann), từ N7 bạn cần các toán tử Fredholm (@def:fred-operator, @def:fred-index), và từ N8 bạn cần chuỗi Fourier trong $L^2$ (@thm:ltwo-riesz-fischer).

Số chiều được tính trên trường số phức, trừ trong @sec:rhpr-hilbert, ở đó số chiều được tính trên trường số thực.
