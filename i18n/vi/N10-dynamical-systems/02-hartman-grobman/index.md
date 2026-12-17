---
title: Tuyến tính hóa và định lý Hartman-Grobman
source: content/N10-dynamical-systems/02-hartman-grobman/index.md
source_hash: "32270c4d"
translator: agent
reviewed_by: ""
---

Hénon muốn có một ánh xạ của mặt phẳng làm được điều mà dòng của các phương trình Lorenz làm, và có thể lặp hàng triệu lần trên máy tính [@henon1976]. Ông tìm ra $H(x, y) = (1 - a x^2 + y, \, b x)$. Với $a = 1.4$ và $b = 0.3$, các quỹ đạo của nó lấp đầy một tập gấp nếp kỳ lạ, chủ đề của Chương 9 và 10. Tuy vậy, gần mỗi điểm bất động trong hai điểm bất động của nó, ánh xạ này lại hiền lành. Trong @fig:hgr-opening, các quỹ đạo của $H$ gần điểm bất động $p_+$ của nó và các quỹ đạo của đạo hàm $DH(p_+)$ đi theo cùng một kiểu, kiểu thứ nhất dọc theo các đường cong và kiểu thứ hai dọc theo các đường thẳng. Vì sao một ánh xạ phi tuyến lại sao chép phần tuyến tính của nó?

::: figure fig:hgr-opening {fig=n10-hgr-opening panels=2 width=1.0}
Ánh xạ Hénon $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ gần điểm bất động $p_+ = (0.6314, 0.1894)$ của nó, với các trị riêng $-1.9237$ và $0.1559$; cả hai hình được vẽ tương đối với $p_+$, với các trục tọa độ đi qua nó. (a) Các quỹ đạo của $H$ từ bốn điểm gần $p_+$, cùng các đường cong ổn định và không ổn định của $p_+$. (b) Các quỹ đạo của ánh xạ tuyến tính $DH(p_+)$ từ cùng bốn điểm đó, cùng các đường thẳng riêng của nó. Mỗi quỹ đạo đi vào dọc theo hướng ổn định dốc và đi ra dọc theo hướng không ổn định thoải, và các điểm của nó luân phiên giữa hai phía của đường thẳng ổn định, vì trị riêng không ổn định là âm.
:::

Chương này trả lời câu hỏi đó. Một điểm bất động là hyperbolic khi đạo hàm không có trị riêng nào có môđun $1$, và định lý Hartman-Grobman nói rằng gần một điểm như vậy, ánh xạ liên hợp tô pô với đạo hàm của nó. N4 đã phát biểu dạng của định lý cho dòng và dùng nó để đọc chân dung pha của các hệ phi tuyến; ở đây ta chứng minh nó, trước hết cho ánh xạ, rồi cho dòng qua ánh xạ thời gian một. Chứng minh tìm phép liên hợp như điểm bất động của một ánh xạ co trên một không gian các hàm bị chặn, và cũng phép lặp đó tính ra nó. Sau đó ta hỏi phép liên hợp có thể trơn tới mức nào, và câu hỏi này dẫn tới các cộng hưởng giữa các trị riêng. Hai mục cuối xét các quỹ đạo tuần hoàn hyperbolic, qua các nhân tử Floquet của chúng, và trường hợp một chiều, nơi Koenigs đưa ra phép liên hợp như một giới hạn.

## Mục tiêu

Sau chương này bạn có thể:

- phân loại một ánh xạ tuyến tính của $\mathbb{R}^n$ theo môđun của các trị riêng của nó, tách $\mathbb{R}^n$ thành các không gian con ổn định và không ổn định của nó, và dựng một chuẩn thích nghi;
- quyết định một điểm bất động của một ánh xạ, một điểm cân bằng của một dòng hay một quỹ đạo tuần hoàn có là hyperbolic hay không, và liên hệ ba khái niệm này qua ánh xạ thời gian một và ánh xạ Poincaré;
- chứng minh định lý Hartman-Grobman cho ánh xạ bằng một ánh xạ co trên các hàm bị chặn, và tính phép liên hợp từ chuỗi của nó;
- suy ra định lý cho dòng từ dạng cho ánh xạ;
- giải thích vì sao phép liên hợp không nhất thiết trơn, và tìm các cộng hưởng ngăn cản một phép tuyến tính hóa $C^2$;
- tính các nhân tử Floquet của một quỹ đạo tuần hoàn trong $\mathbb{R}^3$;
- chứng minh định lý Koenigs cho một điểm bất động hút của một ánh xạ của đường thẳng, và tính hàm Koenigs.

## Kiến thức cần có

Từ @sec:orb-systems và phần còn lại của Chương 1, bạn cần quỹ đạo, điểm bất động hút và ánh xạ Poincaré. Từ N4 bạn cần tuyến tính hóa của dòng (@thm:lzn-hartman-grobman, @lem:lzn-adapted), bất đẳng thức Grönwall (@thm:dep-gronwall), ma trận đơn đạo (@def:lvar-monodromy) và nhân tử của một chu trình phẳng (@eq:pbt-multiplier). Từ A2 bạn cần không gian riêng suy rộng (@def:jor-generalized-eigenspace) và bán kính phổ (@thm:man-gelfand). Từ N3 bạn cần định lý ánh xạ co (@thm:cmap-banach), không gian Banach các hàm liên tục bị chặn (@thm:nsp-ck-banach) và bất đẳng thức giá trị trung bình (@thm:bder-mean-value).
