---
title: Biểu đồ tần số ghép nhóm
source: content/S13-data-and-chance/02-dot-plots-histograms/04-dph-histograms.md
source_hash: "535ed2a0"
translator: agent
reviewed_by: ""
---

Bảng tần số ghép nhóm của Leo ở Mục 3 có 8 khoảng và 8 tần số. Để thấy nó chỉ trong một cái nhìn, bạn ấy vẽ một cột trên mỗi khoảng, cao bằng tần số của khoảng đó. Ta được @fig:dph-opening ở đầu chương. Các cột chạm vào nhau, vì các khoảng chạm vào nhau: khoảng từ 145 đến dưới 150 kết thúc ở chỗ khoảng tiếp theo bắt đầu.

## Vẽ biểu đồ tần số ghép nhóm

::: definition def:dph-histogram (Biểu đồ tần số ghép nhóm) {lean="none: the school name for the picture of a grouped frequency table, drawn as touching bars on a number line"}
Một **biểu đồ tần số ghép nhóm** của một bảng tần số ghép nhóm với các khoảng có độ rộng bằng nhau là một hình vẽ trên một trục số. Trên mỗi khoảng nhóm có một cột với chiều rộng là khoảng đó, và chiều cao là tần số của khoảng. Các cột kề nhau chạm vào nhau, không có khoảng trống giữa chúng.
:::

Biểu đồ tần số ghép nhóm trông giống một biểu đồ cột, nhưng nó khác ở hai điểm. Trục nằm ngang là một trục số, với các giá trị của dữ liệu theo thứ tự. Và các cột chạm vào nhau, vì trục không có lỗ hổng giữa các khoảng. Một khoảng có tần số 0 là một khoảng trống trong dữ liệu, và nó hiện ra như một chỗ trống trên trục.

::: example ex:dph-read (Đọc một biểu đồ tần số ghép nhóm)
Hãy đọc @fig:dph-opening. Có bao nhiêu học sinh thấp hơn 145 cm? Bao nhiêu phần của lớp cao ít nhất 155 cm?

Bước 1. Thấp hơn 145 cm nghĩa là các khoảng từ 135 đến dưới 140 và từ 140 đến dưới 145. Đó là $2 + 3 = 5$ học sinh.

Bước 2. Cao ít nhất 155 cm nghĩa là bốn khoảng cuối: $4 + 3 + 2 + 1 = 10$ học sinh. Đó là $\dfrac{10}{30} = \dfrac{1}{3}$ của lớp.

Bước 3. Ta không nói được có bao nhiêu học sinh thấp hơn 152 cm. Giá trị 152 nằm bên trong một khoảng, và biểu đồ tần số ghép nhóm không cho thấy các chiều cao bên trong khoảng đó.
:::

::: example ex:dph-not-histogram (Một phản ví dụ: biểu đồ cột của các loại)
Biểu đồ cột ở Chương 1 cho thấy các học sinh đến trường bằng cách nào: đi bộ, xe buýt, xe đạp và ô tô. Các cột của nó đứng tách rời nhau, và ta có thể xếp chúng theo bất kỳ thứ tự nào. Đây không phải là một biểu đồ tần số ghép nhóm. Dữ liệu là định tính, nên không có trục số và không có khoảng nào. Biểu đồ tần số ghép nhóm chỉ dành cho dữ liệu định lượng.
:::

## Diện tích các cột

Mắt ta đọc một cột theo diện tích của nó, không chỉ theo chiều cao. Với các độ rộng bằng nhau, điều này không gây hại gì.

::: proposition prop:dph-area (Diện tích tỉ lệ với các tần số)
Trong một biểu đồ tần số ghép nhóm với $K$ khoảng, tất cả có độ rộng $w$, và các tần số $f_1, f_2, \ldots, f_K$, diện tích của cột số $i$ là $w \times f_i$. Vậy tỉ số diện tích của hai cột bằng tỉ số tần số của chúng, và tổng diện tích các cột là $w \times n$, trong đó $n$ là số giá trị dữ liệu.
:::

::: proof
Cột số $i$ là một hình chữ nhật có chiều rộng $w$ và chiều cao $f_i$, nên diện tích của nó là $w \times f_i$. Với hai cột, $\dfrac{w \times f_i}{w \times f_j} = \dfrac{f_i}{f_j}$, vì thừa số chung $w$ được giản ước. Tổng diện tích là $w \times f_1 + w \times f_2 + \cdots + w \times f_K = w \times (f_1 + f_2 + \cdots + f_K)$. Theo Mục 3, mỗi giá trị nằm trong đúng một khoảng, nên tổng các tần số là $n$. Tổng diện tích là $w \times n$.
:::

Vậy phần dữ liệu nằm trong một số khoảng bằng phần của tổng diện tích nằm trên các khoảng đó. Trong @fig:dph-opening, các cột từ 145 đến 155 cm chiếm $\dfrac{7 + 8}{30} = \dfrac{1}{2}$ diện tích, nên một nửa lớp nằm trong phần đó.

## Chọn độ rộng

Độ rộng làm thay đổi hình vẽ. @fig:dph-widths vẽ cùng 30 chiều cao ba lần.

::: figure fig:dph-widths {fig=s13-dph-widths width=1}
Cùng 30 chiều cao với ba độ rộng. (a) 2 cm: các cột nhảy lên nhảy xuống, và khó thấy được hình dạng. (b) 5 cm: hình dạng hiện ra, với một đỉnh. (c) 20 cm: ba cột 2, 22 và 6, và hình dạng bị mất.
:::

Với 2 cm, phần lớn các cột chứa 0, 1, 2 hoặc 3 học sinh, và những sự tình cờ nhỏ của dữ liệu quyết định hình vẽ. Với 20 cm, gần như tất cả học sinh rơi vào một cột, và ta biết được rất ít. Độ rộng 5 cm nằm giữa hai trường hợp đó. Không có quy tắc nào cho độ rộng tốt nhất. Hãy thử hai hoặc ba độ rộng và giữ độ rộng cho thấy hình dạng rõ nhất.

## Các khoảng có độ rộng khác nhau

Đôi khi các khoảng có độ rộng khác nhau. Một viện bảo tàng đếm 40 khách tham quan vào một buổi sáng theo độ tuổi. Có 8 người từ 0 đến dưới 10 tuổi và 10 người từ 10 đến dưới 20 tuổi. Có 7 người từ 20 đến dưới 30 tuổi, và 15 người từ 30 đến dưới 60 tuổi. Ở @fig:dph-unequal (a), chiều cao của mỗi cột là tần số của nó. Cột rộng từ 30 đến 60 trông rất lớn, lớn hơn hẳn các cột khác. Nhưng nó phủ 30 năm, gấp ba lần độ rộng của các cột khác.

::: figure fig:dph-unequal {fig=s13-dph-unequal width=1}
Tuổi của 40 khách tham quan viện bảo tàng. (a) Sai: chiều cao là tần số, và cột rộng trông lớn quá mức. (b) Đúng: chiều cao là tần số cho mỗi năm tuổi, nên diện tích của mỗi cột là tần số của nó.
:::

Theo @prop:dph-area, mắt ta so sánh các diện tích. Vậy ta làm cho diện tích của mỗi cột bằng tần số của nó: chiều cao là tần số chia cho độ rộng. Chiều cao này là một [[rate|tỉ suất]], số khách tham quan cho mỗi năm tuổi. Với bốn khoảng, nó là $\dfrac{8}{10} = 0.8$, $\dfrac{10}{10} = 1$, $\dfrac{7}{10} = 0.7$ và $\dfrac{15}{30} = 0.5$. Ở @fig:dph-unequal (b), cột cuối là cột thấp nhất. Tính cho mỗi năm tuổi, viện bảo tàng có ít khách tham quan từ 30 đến 60 tuổi hơn so với các nhóm khác.

::: pitfall pit:dph-unequal (Độ rộng khác nhau nhưng vẽ chiều cao bằng tần số)
Nếu các độ rộng không bằng nhau mà các chiều cao là các tần số, các cột rộng sẽ trông quá lớn. Hãy chia mỗi tần số cho độ rộng của khoảng của nó, và dùng số này làm chiều cao. Khi đó mỗi diện tích là một tần số, và hình vẽ phản ánh đúng dữ liệu. Với các độ rộng bằng nhau, tất cả các chiều cao được chia cho cùng một số, và hình dạng không thay đổi.
:::

::: check chk:dph-histograms
1. Dùng @fig:dph-opening. Có bao nhiêu học sinh cao ít nhất 150 cm và thấp hơn 160 cm?
2. Vì sao các cột của một biểu đồ tần số ghép nhóm chạm vào nhau?
3. Một biểu đồ tần số ghép nhóm có các khoảng độ rộng 10 và các tần số 3, 9, 6 và 2. Tổng diện tích các cột là bao nhiêu?
4. Một khoảng từ 20 đến dưới 50 chứa 12 giá trị. Cột của nó cao bao nhiêu, khi diện tích của mỗi cột là tần số của nó?
:::
