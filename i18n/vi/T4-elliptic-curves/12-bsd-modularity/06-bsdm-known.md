---
title: "Những gì đã được chứng minh"
source: content/T4-elliptic-curves/12-bsd-modularity/06-bsdm-known.md
source_hash: "253c83ab"
translator: agent
reviewed_by: ""
---

Giả thuyết chưa được chứng minh trong trường hợp tổng quát, nhưng một số phần của nó đã là định lý. Chúng cần định lý modula, hoặc với các đường cong có phép nhân phức thì cần lý thuyết cũ hơn về các đặc trưng Hecke. Mục này liệt kê chúng mà không chứng minh. Một bản thảo của OpenAI, đề ngày 7 tháng 10 năm 2026, tuyên bố dạng mạnh cho mỗi đường cong mà nhóm Selmer lũy thừa $q$ có đối hạng $0$ hoặc $1$ với một số nguyên tố $q$ nào đó [@openai2026o]. Nếu Ш$(E)$ hữu hạn, đối hạng này bằng hạng của $E(\mathbb{Q})$. Bản thảo không tuyên bố gì khi đối hạng ít nhất là 2. Hai bản thảo sau đó của OpenAI cùng đề ngày 19 tháng 12 năm 2026. Một bản tuyên bố dạng yếu cho mọi đường cong eliptic trên $\mathbb{Q}$ [@openai2026dc]. Bản kia tuyên bố rằng Ш hữu hạn với mọi đường cong eliptic trên một trường số [@openai2026dd]. Vào lúc viết sách, cả ba bản đều chưa được bình duyệt, và chương này không dùng đến chúng.

## Hạng giải tích 0 và 1

Kết quả đầu tiên đến với các đường cong có phép nhân phức của Chương 10. Năm 1977, Coates và Wiles chứng minh rằng nếu $E$ có phép nhân phức và $L(E, 1) \ne 0$, thì $E(\mathbb{Q})$ hữu hạn [@coates1977]. Với $y^2 = x^3 - x$, đường cong có phép nhân phức bởi $\mathbb{Z}[i]$, chương trình cho $L(E, 1) = 0.6555143886$. Giá trị này cách xa 0, và một cận sai số như trong @prop:bsdm-37-check làm cho điều đó chặt chẽ. Vậy hạng bằng 0, điều mà Fermat đã biết bằng phép xuống thang: 1 không là số đồng dư (@thm:cnum-congruent-rank). Trường hợp tổng quát với hạng giải tích không quá 1 đến mười năm sau.

::: theorem thm:bsdm-gross-zagier-kolyvagin (Gross-Zagier và Kolyvagin)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ với $r_{\mathrm{an}} \le 1$. Khi đó hạng của $E(\mathbb{Q})$ bằng $r_{\mathrm{an}}$, và Ш$(E)$ hữu hạn.
:::

Ta phát biểu định lý này mà không chứng minh. Cho $K$ là một trường bậc hai ảo. Gross và Zagier chứng minh rằng $L'(E/K, 1)$ là một bội của độ cao chính tắc của một điểm Heegner $P_K$ [@gross1986]. Vậy $L'(E/K, 1) \ne 0$ buộc $P_K$ có cấp vô hạn. Kolyvagin dùng các điểm Heegner trên một tháp các trường để chặn các nhóm Selmer, và do đó chặn hạng và Ш [@kolyvagin1988]. Định lý modula cung cấp các điểm Heegner qua ánh xạ $X_0(N) \to E$. Bump, Friedberg và Hoffstein, cùng Murty và Murty, tìm được một $K$ phù hợp cho mỗi đường cong.

Vậy dạng yếu đúng khi $r_{\mathrm{an}} \le 1$, như với 11a3 và 37a. Về sau Kato, cùng Skinner và Urban, chứng minh một số phần của dạng mạnh cho nhiều đường cong có hạng giải tích 0.

## Hạng giải tích 2 trở lên

Ở đây, trong trường hợp tổng quát, ta biết rất ít. Với 389a, phép xuống thang cho hạng 2, và $r_{\mathrm{an}} = 2$ theo Mục 12.3. Với 5077a, phép xuống thang cho hạng 3, và $r_{\mathrm{an}} = 3$ theo Buhler, Gross và Zagier. Vậy dạng yếu đúng cho hai đường cong này. Nhưng chưa có chứng minh nào đã được bình duyệt rằng Ш$(E)$ hữu hạn, dù chỉ cho một đường cong với $r_{\mathrm{an}} \ge 2$. Khi đó dạng mạnh chỉ là một khẳng định bằng số, dự đoán $m = 1$ cho 389a và 5077a.

Cũng chưa có chứng minh nào đã được bình duyệt rằng trong trường hợp tổng quát $r_{\mathrm{an}} \ge 2$ kéo theo hạng ít nhất bằng 2. Các điểm Heegner có độ cao 0 khi $L'(E/K, 1) = 0$, và chưa có cách dựng điểm tổng quát nào khác với chứng minh đã được bình duyệt. @fig:bsdm-known tóm tắt những gì đã được chứng minh.

::: figure fig:bsdm-known {fig=t4-bsdm-known width=0.95}
Những gì đã được chứng minh về giả thuyết, theo hạng giải tích. Với $r_{\mathrm{an}} = 0$: hạng 0 (Coates-Wiles 1977 cho các đường cong có phép nhân phức) và, trong trường hợp tổng quát, hạng 0 và Ш hữu hạn (Gross-Zagier và Kolyvagin). Với $r_{\mathrm{an}} = 1$: hạng 1 và Ш hữu hạn (Gross-Zagier và Kolyvagin). Với $r_{\mathrm{an}} \ge 2$: dạng yếu được kiểm tra cho từng đường cong như 389a và 5077a; tính hữu hạn của Ш chưa biết cho đường cong nào.
:::

Năm 2000, Viện Toán học Clay chọn giả thuyết này là một trong bảy Bài toán Thiên niên kỷ của viện.

## Hạng trung bình

Mỗi trường hợp xảy ra thường xuyên đến mức nào? Ta sắp xếp các đường cong $y^2 = x^3 + Ax + B$ theo độ lớn của $\max(4|A|^3, 27B^2)$. Bhargava và Shankar chứng minh rằng kích thước trung bình của nhóm 2-Selmer bằng 3 [@bhargava2015]. Nhóm này, như trong Chương 5, có ít nhất $2^r$ phần tử. Vì $2r \le 2^r$ với mọi $r \ge 0$, trung bình của $2r$ không quá 3, và hạng trung bình không quá $1.5$. Người ta phỏng đoán rằng một nửa số đường cong có hạng 0 và một nửa có hạng 1.

@fig:bsdm-ranks cho thấy một cuộc thống kê nhỏ được thực hiện bằng hàm `Survey` của `examples/T4/lseries`. Phép tìm kiếm bỏ sót nhiều lớp. Các lớp có hạng 2 có độ dẫn 389, 433, 563, 571, 643, 655, 707, 709, 817, 997 và 997. Độ dẫn nhỏ nhất có hạng 3 là 5077 [@cremona1997]. Mẫu bị lệch, nên việc nó có nhiều đường cong hạng 1 hơn không nói lên điều gì về các trung bình ở trên.

::: figure fig:bsdm-ranks {fig=t4-bsdm-ranks width=0.8}
Hạng giải tích của 192 lớp đẳng giống có độ dẫn nhỏ hơn 1000, tìm được bằng một phép tìm kiếm trên các phương trình với $a_1, a_3 \in \{0, 1\}$, $a_2 \in \{-1, 0, 1\}$, $|a_4|, |a_6| \le 100$ và biệt thức nguyên tố cùng nhau với 6. Có 75 lớp hạng 0, 106 lớp hạng 1 và 11 lớp hạng 2. Các hạng được tính bằng số: một giá trị đầu nhỏ hơn $10^{-6}$ được tính là 0.
:::

## Chủ đề này đi về đâu

T16 dựng các nhóm Selmer và Ш trên các trường số, cùng thuật toán Tate. T7 trình bày các dạng modula với mọi trọng số và các toán tử Hecke. T12 nghiên cứu tác động Galois trên $E[p]$ và trên môđun Tate (@def:isog-tate-module), ngôn ngữ của Ribet và Wiles. T10 đưa giả thuyết lên các đa tạp abel.

::: check chk:bsdm-known
1. Định lý nào chứng minh rằng 37a có hạng đúng bằng 1?
2. Một đường cong có $w(E) = 1$ và $L(E, 1) = 0$. @thm:bsdm-gross-zagier-kolyvagin nói gì về nó?
3. Vì sao dạng mạnh chỉ là một khẳng định bằng số với 389a?
:::
