---
title: "Tóm tắt"
source: content/S17-functions-and-graphs/07-dividing-polynomials/summary.md
source_hash: "093c039e"
translator: agent
reviewed_by: ""
---

1. Phép chia đa thức theo cột lặp lại một bước: chia hạng tử cao nhất của dư tạm thời cho hạng tử cao nhất của đa thức chia, nhân đa thức chia với kết quả, rồi trừ đi. Nó dừng khi dư tạm thời bằng 0 hoặc có bậc nhỏ hơn đa thức chia.
2. Mỗi bước giữ cho $p = d\,q + r$ luôn đúng và làm giảm bậc của $r$, nên phép chia theo cột luôn dừng.
3. Định lý về phép chia: với các đa thức $p$ và $d \ne 0$, có đúng một cặp $q$, $r$ với $p = d\,q + r$ và $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$. Chúng là thương và dư.
4. Nếu bậc $k$ của $p$ lớn hơn hoặc bằng bậc $n$ của $d$, thương có bậc $k - n$.
5. Một đa thức monic có hệ số cao nhất bằng 1. Nếu $p$ và $d$ có hệ số nguyên và $d$ là đa thức monic, thì thương và dư có hệ số nguyên.
6. Sơ đồ Horner để chia cho $x - a$ chỉ giữ lại các hệ số: $b_{n-1} = a_n$, $b_{k-1} = a_k + a\,b_k$, $r = a_0 + a\,b_0$. Đây là các bước của cách tính lồng nhau của Horner, và số cuối cùng là dư.
7. Một phân thức thực sự $\frac{r}{d}$ có $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$. Luôn có $\frac{p}{d} = q + \frac{r}{d}$ tại những chỗ mà $d(x) \ne 0$.
8. Một phân thức thực sự trở nên nhỏ khi $|x|$ lớn: giá trị tuyệt đối của nó không quá $\frac{C}{|x|}$ với $|x| \ge M$. Vậy với $|x|$ lớn, đồ thị của $\frac{p}{d}$ tiến sát tới đồ thị của thương.
9. Thuật toán Euclid chia $p$ cho $s$, rồi chia $s$ cho dư, và cứ thế tiếp tục. Dư cuối cùng khác 0, sau khi được làm thành đa thức monic, là ước chung lớn nhất.
10. Các nghiệm chung của hai đa thức là các nghiệm của ước chung lớn nhất của chúng.
