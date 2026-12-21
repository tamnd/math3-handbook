---
title: "Độ lệch và định lý sáu độ lệch chuẩn của Spencer"
source: content/D4-probabilistic-method/10-discrepancy/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ta có $n$ điểm và $m$ tập điểm. Ta muốn tô mỗi điểm màu đỏ hoặc màu xanh sao cho mỗi tập có số điểm đỏ xấp xỉ số điểm xanh. Viết $+1$ cho màu đỏ và $-1$ cho màu xanh. Khi đó một phép tô màu là một vectơ dấu, và phần trội của đỏ so với xanh trong một tập là tổng các dấu trên tập đó. @fig:dsc-opening cho một ví dụ.

::: figure fig:dsc-opening {fig=d4-dsc-opening width=1}
Tám tập trên tám điểm (hạt giống 5). Hàng $i$ là tập $S_i$, và một ô được tô đậm nghĩa là điểm của cột đó thuộc $S_i$. Mỗi ô được tô đậm với xác suất $1/2$. Các dấu phía trên các cột cho một phép tô màu $\chi$, và các số bên phải là các tổng $\chi(S_i)$. (a) Mọi điểm đều đỏ, nên các tổng là kích thước của các tập, từ 2 đến 6. (b) Một phép tô màu tốt nhất, với mọi tổng bằng $-1$, $0$ hoặc $1$. Cận của @thm:dsc-random cho các tập này là $\sqrt{16 \ln 16} = 6.66$.
:::

Một phép tô màu ngẫu nhiên cho mỗi tổng trung bình bằng 0 và độ lệch chuẩn không quá $\sqrt{n}$. Với nhiều hệ gồm $n$ tập trên $n$ điểm, tổng lớn nhất trong $n$ tổng khi đó có cấp $\sqrt{n \ln n}$. Vậy một phép tô màu ngẫu nhiên là tốt, nhưng không phải tốt nhất. Năm 1985, Spencer chứng minh rằng $n$ tập trên $n$ điểm luôn có một phép tô màu với mọi tổng không vượt quá $6 \sqrt{n}$, tức là sáu độ lệch chuẩn. Chứng minh tô màu các điểm theo từng vòng, và mỗi vòng dùng nguyên lý chuồng bồ câu trên một số rất lớn các phép tô màu.

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ lệch của các hệ tập nhỏ, và chứng minh cận $\sqrt{2 n \ln(2m)}$ của một phép tô màu ngẫu nhiên;
- chứng minh rằng các tập của một ma trận Hadamard cấp $n$ có độ lệch ít nhất $\sqrt{n}/2$, và rằng hầu hết các hệ gồm $n$ tập ngẫu nhiên có độ lệch lớn hơn $\sqrt{n}/8$;
- chứng minh bổ đề tô màu một phần bằng các hộp và nguyên lý chuồng bồ câu;
- chứng minh rằng $n$ tập trên $n$ điểm có độ lệch không quá $120 \sqrt{n}$, và phát biểu hằng số 6 của Spencer;
- chứng minh cận $2t - 1$ của Beck và Fiala bằng một phép tô màu thả nổi và đại số tuyến tính;
- định nghĩa độ lệch di truyền và độ lệch tuyến tính, và chứng minh rằng độ lệch tuyến tính không vượt quá hai lần độ lệch di truyền;
- chạy bốn thuật toán tô màu dưới dạng chương trình, và so sánh các phép tô màu của chúng.

## Kiến thức cần có

Từ Chương 1, bạn cần [[hypergraph|siêu đồ thị]] (@def:fmm-hypergraph) và [[property-b|tính chất B]] (@def:fmm-property-b). Từ P1, bạn cần [[independent-random-variables|các biến ngẫu nhiên độc lập]], bất đẳng thức Hoeffding (@thm:hoeffding), cận hợp (@thm:union-bound) và bất đẳng thức Markov (@thm:markov-inequality). Từ A1, bạn cần [[orthogonal-matrix|ma trận trực giao]] (@def:orthogonal-matrix, @prop:orthogonal-matrix), [[rayleigh-quotient|thương Rayleigh]] (@def:rayleigh-quotient) và sự kiện rằng một hệ [[homogeneous-system|thuần nhất]] có nhiều ẩn hơn phương trình thì có một nghiệm khác 0 (@cor:more-unknowns). Từ F1, bạn cần [[pigeonhole-principle|nguyên lý chuồng bồ câu]] và [[binomial-coefficient|hệ số nhị thức]], và từ D1 bạn cần dạng tổng quát của nguyên lý này (@thm:pigeonhole-general). Từ N3, bạn cần [[hamming-distance|khoảng cách Hamming]] (@def:ms-hamming-distance).
