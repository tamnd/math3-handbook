---
title: "Một vòng tám mệnh đề tuyển"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/01-alll-opening.md
source_hash: "f35edcbd"
translator: agent
reviewed_by: ""
---

Lấy $16$ biến Boole $x_1, \dots, x_{16}$ và đặt $x_{17} = x_1$. Với $i = 1, \dots, 8$, đặt

$$
C_i = \neg x_{2i-1} \vee x_{2i} \vee x_{2i+1}.
$$

Công thức $\varphi = C_1 \wedge \dots \wedge C_8$ là công thức vòng của chương này. @fig:alll-clauses cho thấy các mệnh đề tuyển của nó gặp nhau như thế nào.

::: example ex:alll-ring (Công thức vòng)
Mệnh đề tuyển $C_i$ sai khi và chỉ khi $x_{2i-1} = 1$, $x_{2i} = 0$ và $x_{2i+1} = 0$. Với các giá trị ngẫu nhiên đều, điều này có xác suất $1/8$. Mệnh đề tuyển $C_i$ có chung biến $x_{2i+1}$ với $C_{i+1}$, và nó không có biến chung nào với mệnh đề tuyển nào khác. Vậy đồ thị phụ thuộc của các mệnh đề tuyển là chu trình trên $8$ đỉnh, như trong @ex:lll-ring.

Hai mệnh đề tuyển gặp nhau không bao giờ cùng sai. Mệnh đề tuyển $C_i$ cần $x_{2i+1} = 0$ để sai, còn $C_{i+1}$ cần $x_{2i+1} = 1$. Chương trình `TestNumbersRing` trong `examples/D15/lll` kiểm tra cả $2^{16} = 65536$ phép gán, và $18464$ phép gán trong số đó thỏa mãn $\varphi$. @sec:alll-prs tìm lại số này từ đồ thị phụ thuộc. Vậy công thức đúng với xác suất

$$
\frac{18464}{65536} = \frac{577}{2048} \approx 0.2817.
$$
:::

Bây giờ hãy chạy thuật toán lấy mẫu lại của D4 Chương 5 (@alg:lll-ksat) trên $\varphi$. Rút cả $16$ giá trị bằng các đồng xu cân đối. Chừng nào còn một mệnh đề tuyển sai, hãy lấy mệnh đề tuyển sai đầu tiên và rút giá trị mới cho ba biến của nó.

::: example ex:alll-ring-run (Một lần chạy bằng tay)
Chúng tôi rút các bit bằng bộ sinh `rand.NewPCG(2026, 50)` của Go. Các giá trị được viết thành một xâu $x_1 x_2 \dots x_{16}$.

| bước | giá trị | mệnh đề tuyển sai | lấy mẫu lại |
| --- | --- | --- | --- |
| $0$ | `1000000110000100` | $C_1$, $C_5$ | $C_1$ |
| $1$ | `1110000110000100` | $C_2$, $C_5$ | $C_2$ |
| $2$ | `1111000110000100` | $C_5$ | $C_5$ |
| $3$ | `1111000110000100` | $C_5$ | $C_5$ |
| $4$ | `1111000111000100` | không có | |

Các giá trị mới của bốn bước là $111$ cho $(x_1, x_2, x_3)$, $110$ cho $(x_3, x_4, x_5)$, $100$ rồi $110$ cho $(x_9, x_{10}, x_{11})$. Bước của $C_1$ đặt $x_3 = 1$, và điều này làm $C_2$ sai. Bước thứ ba rút lại đúng các giá trị cũ của $C_5$, nên $C_5$ vẫn sai. Sau bốn lần lấy mẫu lại, mọi mệnh đề tuyển đều đúng.
:::

Thuật toán này là Las Vegas: khi nó dừng, đầu ra của nó thỏa mãn $\varphi$, và chỉ thời gian chạy của nó là ngẫu nhiên. Trung bình một lần chạy dài bao nhiêu? Chương trình `TestNumbersRing` thực hiện $10^5$ lần chạy với bộ sinh `rand.NewPCG(2026, 81)`. Số lần lấy mẫu lại trung bình là $1.6541 \pm 0.0104$, với khoảng tin cậy 95% có dạng trung bình $\pm 1.96\, s/\sqrt{\text{số lần chạy}}$, trong đó $s$ là độ lệch chuẩn mẫu. Trong $28243$ lần chạy, các giá trị đầu tiên đã thỏa mãn $\varphi$ và không cần lấy mẫu lại lần nào.

Chương này giải thích các con số trên theo ba cách. @sec:alll-resampling nhắc lại cận của Moser và Tardos, cận này cho nhiều nhất là $4$. @sec:alll-incompressible và @sec:alll-entropy đưa ra một chứng minh thứ hai rằng trung bình là hữu hạn, bằng cách đếm bit. @sec:alll-beyond đưa ra cận chặt hơn của Kolipaka và Szegedy, $956/577 \approx 1.657$ (@thm:alll-kolipaka-szegedy). Vòng là một thể hiện cực biên, nên đây chính là giá trị trung bình đúng (@thm:alll-prs-time). Và @sec:alll-prs chỉ ra rằng, vì các mệnh đề tuyển gặp nhau không bao giờ cùng sai, một thay đổi nhỏ của thuật toán cho một phép gán thỏa mãn ngẫu nhiên đều.

::: check chk:alll-opening

1. Các mệnh đề tuyển $C_1$ và $C_3$ của công thức vòng có thể cùng sai không? Vì sao $C_1$ và $C_2$ không thể cùng sai?
:::
