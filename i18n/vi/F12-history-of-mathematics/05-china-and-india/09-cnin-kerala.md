---
title: Các chuỗi Kerala
source: content/F12-history-of-mathematics/05-china-and-india/09-cnin-kerala.md
source_hash: "fc58c667"
translator: agent
reviewed_by: ""
---

Năm 1834 Charles Whish mô tả các câu thơ tiếng Phạn về hình tròn từ Malabar, trên bờ biển tây nam của Ấn Độ [@whish1834]. Ông lấy một câu thơ từ *Tantra Sangraha* (p. 512). Câu thơ nhân đường kính với 4, rồi lần lượt trừ và cộng bốn lần đường kính chia cho 3, 5, 7, 9, 11 và cứ thế. Với đường kính 1, đây là chuỗi $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ của @ex:ps-log2-leibniz. Chuỗi hội tụ chậm, nên câu thơ thêm một số hạng cuối: “lấy một nửa số chẵn ngay dưới số chia lẻ cuối làm số nhân, và bình phương của nó cộng một làm số chia” (p. 512).

## Phần dư

::: theorem thm:cnin-madhava-bounds (Phần dư của chuỗi) {lean="none: an integral identity and two inequalities, proved in full here"}
Với $n \ge 1$, cho $S_n = \sum_{j=1}^{n} (-1)^{j-1}/(2j - 1)$ và $I_n = \int_0^1 x^{2n}/(1 + x^2)\, dx$. Khi đó
$$ \frac{\pi}{4} = S_n + (-1)^n I_n, \qquad \frac{1}{4n + 2} < I_n < \frac{1}{4n - 2}. $$ {#eq:cnin-madhava}
:::

::: proof
Với mọi $x$, tổng của một chuỗi hình học cho
$$ \frac{1}{1 + x^2} = \sum_{j=0}^{n-1} (-1)^j x^{2j} + (-1)^n \frac{x^{2n}}{1 + x^2}. $$
Lấy tích phân từ 0 tới 1. Vế trái cho $\arctan 1 = \pi/4$, và tổng cho $S_n$. Tiếp theo, $I_n + I_{n+1} = \int_0^1 x^{2n}\, dx = 1/(2n + 1)$. Trên $(0, 1)$ ta có $x^{2n+2} < x^{2n}$, nên $I_{n+1} < I_n$ với mọi $n \ge 0$. Do đó $2I_{n+1} < 1/(2n + 1) < 2I_n$, và điều này cho cận dưới. Cùng lập luận đó, sớm hơn một bước, cho $2I_n < I_{n-1} + I_n = 1/(2n - 1)$, tức là cận trên.
:::

Vậy $4S_n$ lệch khỏi $\pi$ khoảng $1/n$, và một nghìn số hạng để lại sai số khoảng 0.001.

## Số hạng hiệu chỉnh cuối của Madhava

Ta đọc “số chẵn” là $p = 2n$, trong đó $1/(2n - 1)$ là số hạng cuối được lấy. Khi đó quy tắc ở p. 512 cộng $(-1)^n c_n$ vào $S_n$, với $c_n = n/(4n^2 + 1)$. Whish in số hạng này ở p. 513. Một câu thơ thứ hai ở đó cho một số hạng tốt hơn, theo cách đọc của chúng ta là $(n^2 + 1)/(n(4n^2 + 5))$. Dani gọi một số hạng như vậy là *antya samskara*, “số hạng hiệu chỉnh cuối”, và gán nó cho Madhava [@dani2017, p. 16]. Ta gọi nó là **số hạng hiệu chỉnh cuối của Madhava** (Madhava's end correction). Cả hai số hạng đều nằm giữa các cận của @thm:cnin-madhava-bounds. Chẳng hạn, $n(4n + 2) > 4n^2 + 1 > n(4n - 2)$ đặt $c_n$ vào đó.

Bảng cho $4(S_n + (-1)^n c_n) - \pi$ với ba lựa chọn, và @fig:cnin-madhava cho thấy chúng tới $n = 50$.

| $n$ | không hiệu chỉnh | hiệu chỉnh thứ nhất | hiệu chỉnh thứ hai |
| --- | --- | --- | --- |
| 5 | $1.98 \cdot 10^{-1}$ | $7.01 \cdot 10^{-5}$ | $-5.35 \cdot 10^{-6}$ |
| 10 | $-9.98 \cdot 10^{-2}$ | $-2.41 \cdot 10^{-6}$ | $5.18 \cdot 10^{-8}$ |
| 20 | $-5.00 \cdot 10^{-2}$ | $-7.74 \cdot 10^{-8}$ | $4.30 \cdot 10^{-10}$ |

::: figure fig:cnin-madhava {fig=f12-cnin-madhava width=0.8}
Lôgarit cơ số 10 của sai số của $4(S_n + (-1)^n c_n)$ theo $n$. Ba đường cong dùng: không hiệu chỉnh, và hai số hạng hiệu chỉnh của Whish, p. 513, đọc với $p = 2n$.
:::

Với số hạng hiệu chỉnh thứ hai, 50 số hạng cho $\pi$ tới 11 chữ số thập phân. Dani kể một giá trị mà Sankara Variar gán cho Madhava năm 1556: một hình tròn đường kính 900000000000 có chu vi 2827433388233. Giá trị này “chính xác tới 11 chữ số thập phân, khi làm tròn” (p. 16). Giá trị thật đã làm tròn là 2827433388231, và Krishnachandran chỉ ra rằng, “trừ một trường hợp khó xảy ra”, không chuỗi nào được gán cho Madhava cho ra giá trị đã nêu [@krishnachandran2024, p. 1]. Cả hai bài đều là bản tiền ấn phẩm, chưa được bình duyệt. Dani đặt Madhava vào nửa sau của thế kỷ mười bốn (p. 16).

## Câu hỏi về sự truyền bá

Whish phát biểu như “một sự kiện” rằng “việc phát minh các chuỗi vô hạn có những dạng này bắt nguồn từ Malabar” (p. 521). Cùng trang đó nói rằng người châu Âu biết các dạng này qua các fluxion (lưu số) của Newton. Các kết quả Kerala có được mang tới châu Âu không? Almeida và Joseph lập luận rằng các nhà truyền giáo Dòng Tên ở Malabar có thể đã mang chúng đi. Trong một bản sao trên mạng của bài báo của họ, đề năm 2007, họ viết “Tất cả điều này là bằng chứng hoàn cảnh” và đề xuất những phép kiểm tra mạnh hơn [@almeidajoseph2007]. Bài điểm sách của Plofker về một cuốn sách sau đó của Joseph trích lời ông: việc tìm kiếm trong các kho lưu trữ “không đem lại bằng chứng trực tiếp nào về sự truyền bá được phỏng đoán” [@plofker2013, p. 59]. Bà cũng ghi nhận “sự vắng mặt hoàn toàn (cho tới nay) của các dấu vết có thể phát hiện của tư liệu Kerala” trong các văn bản châu Âu (p. 61). Mục 8.8 trở lại phía châu Âu.

*Phát biểu lại mất đi những gì.* Các câu thơ cho một quy tắc cho một đường kính, không có chứng minh, và tích phân là của chúng ta. Whish mô tả $p$ theo hai cách (p. 513). Với số hạng thứ nhất, nó là số chia lẻ cuối “bớt đi một đơn vị”, và với số hạng thứ hai, nó là số chia đó “tăng thêm một đơn vị”. Cách đọc $p = 2n$ cho cả hai là của chúng ta. Đó là cách đọc làm cho cả hai số hạng gần với $I_n$. Câu hỏi về sự truyền bá vẫn để ngỏ ở đây: chúng tôi kể lại các khẳng định và bằng chứng, và không quyết định điều gì.

::: check chk:cnin-kerala

1. Tính $I_1$ và kiểm tra các cận của @thm:cnin-madhava-bounds với $n = 1$.
2. Tính $4(S_2 + c_2)$ với số hạng hiệu chỉnh thứ nhất và so sánh nó với $\pi$.
3. Những khẳng định nào trong mục này dựa trên một bản tiền ấn phẩm?

:::
