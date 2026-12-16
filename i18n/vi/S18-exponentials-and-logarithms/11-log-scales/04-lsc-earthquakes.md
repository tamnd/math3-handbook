---
title: Độ lớn của một trận động đất
source: content/S18-exponentials-and-logarithms/11-log-scales/04-lsc-earthquakes.md
source_hash: "6c0b2408"
translator: agent
reviewed_by: ""
---

Một máy ghi địa chấn vẽ sự rung lắc của mặt đất thành một đường lượn sóng. Một trận động đất nhỏ làm cây bút của máy dịch đi một phần nhỏ của milimét. Một trận lớn, ở cùng khoảng cách, làm nó dịch đi xa đến mức đường vẽ ra khỏi tờ giấy. Năm 1935 Charles Richter, ở phòng thí nghiệm địa chấn tại Pasadena, muốn có một con số cho kích thước của mỗi trận động đất ở miền nam California [@richter1935]. Các biên độ mà ông đo trải dài nhiều bậc độ lớn, nên ông dùng lôgarit của chúng.

## Định nghĩa của Richter

Richter dùng một loại máy ghi địa chấn, và ông hiệu chỉnh mỗi số đo về khoảng cách 100 km tính từ tâm của trận động đất. Ta phát biểu thang đo của ông cho khoảng cách này.

::: definition def:lsc-magnitude (Độ lớn của một trận động đất)
Cho $A$ là biên độ lớn nhất, tính bằng milimét, do một máy ghi địa chấn chuẩn vẽ ra ở khoảng cách 100 km từ tâm của một trận động đất. **Độ lớn động đất** của trận động đất đó là
$$ M = \log \frac{A}{A_0}, \qquad A_0 = 0.001\ \mathrm{mm}. $$
:::

Một trận động đất làm cây bút dịch đi 1 mm ở khoảng cách 100 km có độ lớn $\log \frac{1}{0.001} = \log 1000 = 3$. Một trận với 10 mm có độ lớn 4. @fig:lsc-seismogram cho thấy hai bản ghi trên cùng một tỉ lệ. Với các khoảng cách khác, nhà địa chấn học hiệu chỉnh $A$ bằng một bảng, vì sóng yếu đi trên đường lan truyền.

::: figure fig:lsc-seismogram {fig=s18-lsc-seismogram width=1}
Hai bản ghi vẽ trên cùng một tỉ lệ, ở khoảng cách 100 km từ tâm. (a) Dao động lớn nhất là 1 mm, nên $M = 3$. (b) Dao động lớn nhất là 10 mm, nên $M = 4$.
:::

::: proposition prop:lsc-amplitude (Một bước là một thừa số 10 về biên độ)
Cho hai trận động đất có độ lớn $M_1$ và $M_2$ và biên độ $A_1$ và $A_2$ ở khoảng cách 100 km. Khi đó
$$ M_1 - M_2 = \log \frac{A_1}{A_2}, \qquad \frac{A_1}{A_2} = 10^{M_1 - M_2}. $$
Vậy mỗi bước 1 của độ lớn nhân biên độ với 10.
:::

::: proof
Theo quy tắc thương (@thm:logl-quotient), $M_1 - M_2 = (\log A_1 - \log A_0) - (\log A_2 - \log A_0) = \log A_1 - \log A_2 = \log \frac{A_1}{A_2}$. Công thức thứ hai suy ra từ @prop:logd-cancel.
:::

Mức chuẩn $A_0$ biến mất khỏi hiệu. Một độ lớn có thể là số âm: một rung động rất nhỏ với $A = 0.0001$ mm ở khoảng cách 100 km có $M = -1$. Trong công thức, độ lớn không có giới hạn trên, nhưng đất đá của Trái Đất đặt ra một giới hạn. Trận động đất lớn nhất từng được ghi lại, ở Chile năm 1960, có độ lớn khoảng 9,5.

::: pitfall pit:lsc-twice
“Một trận động đất độ lớn 8 mạnh gấp đôi một trận độ lớn 4.” Không. Hiệu là 4 bước, nên biên độ của trận thứ nhất gấp $10^4 = 10\,000$ lần biên độ của trận thứ hai. Một thang đo theo phép nhân không cho phép những phát biểu như “độ lớn gấp đôi, kích thước gấp đôi”.
:::

## Năng lượng của một trận động đất

Biên độ không phải là tất cả. Một trận động đất lớn còn rung lâu hơn và trên một vùng rộng hơn. Trong những năm 1950, Beno Gutenberg và Richter liên hệ độ lớn với năng lượng $E$ của sóng [@gutenberg1956]. Tính bằng jun, hệ thức của họ xấp xỉ là
$$ \log E = 1.5 M + 4.8. $$

::: proposition prop:lsc-energy (Một bước là một thừa số 32 về năng lượng)
Nếu hai trận động đất có độ lớn $M_1$ và $M_2$, tỉ số năng lượng của chúng là
$$ \frac{E_1}{E_2} = 10^{1.5 (M_1 - M_2)}. $$
Một bước độ lớn nhân năng lượng với $10^{1.5} \approx 31.6$, và hai bước nhân nó với $10^3 = 1000$.
:::

::: proof
Trừ hai hệ thức cho nhau: $\log E_1 - \log E_2 = 1.5 M_1 - 1.5 M_2$. Theo quy tắc thương, $\log \frac{E_1}{E_2} = 1.5 (M_1 - M_2)$, và @prop:logd-cancel cho tỉ số. Cuối cùng $10^{1.5} = 10\sqrt{10} \approx 31.6$.
:::

Vậy một bước là khoảng 32 lần năng lượng, và hai bước là khoảng $32 \cdot 32 \approx 1000$ lần. @fig:lsc-energy vẽ các thừa số này thành các khối.

::: figure fig:lsc-energy {fig=s18-lsc-energy width=0.7}
Năng lượng của một trận động đất vẽ thành các khối. Một khối cho độ lớn $M$, 32 khối cho $M + 1$, và $32 \cdot 32 = 1024$ khối, khoảng 1000, cho $M + 2$.
:::

::: example ex:lsc-japan-haiti (Nhật Bản và Haiti)
Trận động đất ở Haiti vào tháng 1 năm 2010 có độ lớn 7,0. Trận động đất ngoài khơi Nhật Bản vào tháng 3 năm 2011 lúc đầu được báo với độ lớn 9,0. Hãy so sánh chúng với các giá trị này. (Danh mục của USGS hiện cho giá trị 9,1 với Nhật Bản [@usgs2026].)

Hiệu là 2. Theo @prop:lsc-amplitude tỉ số biên độ là $10^2 = 100$, và theo @prop:lsc-energy tỉ số năng lượng là $10^3 = 1000$. Một số sách nói rằng trận động đất ở Nhật Bản “mạnh hơn 100 lần” [@abramson2021]. Điều đó đúng với biên độ, còn năng lượng thì lớn gấp khoảng 1000 lần. Khi bạn so sánh hai trận động đất, hãy nói rõ bạn muốn nói đến tỉ số nào.
:::

::: example ex:lsc-magnitude-6 (Một trận động đất độ lớn 6)
Tìm năng lượng của một trận động đất độ lớn 6.

Hệ thức cho $\log E = 1.5 \cdot 6 + 4.8 = 13.8$, nên $E = 10^{13.8} \approx 6.3 \cdot 10^{13}$ jun. Con số này xấp xỉ năng lượng của quả bom nguyên tử đã phá hủy Hiroshima năm 1945, khoảng 15 kilôtấn thuốc nổ, tức là $6.3 \cdot 10^{13}$ jun [@malik1985]. Một trận động đất độ lớn 9 có năng lượng gấp $10^{4.5} \approx 32\,000$ lần.
:::

Quy tắc năng lượng cũng cho ta biết rằng nhân đôi năng lượng chỉ cộng thêm $\frac{\log 2}{1.5} \approx 0.2$ vào độ lớn. Vậy một bản tin đổi độ lớn từ 6,8 thành 7,0 nói rằng năng lượng gấp khoảng đôi ước lượng đầu tiên.

## Trái Đất rung lắc thường xuyên đến mức nào

Các trận động đất nhỏ thì phổ biến và các trận lớn thì hiếm. @fig:lsc-count cho thấy các số đếm đã làm tròn cho toàn bộ Trái Đất trong một năm. Đó là một [[semi-log-graph|đồ thị nửa lôgarit]], như trong Chương 10: trục dọc là một thang lôgarit. Các điểm nằm gần một đường thẳng: mỗi bước độ lớn có số trận động đất ít hơn khoảng 10 lần.

::: figure fig:lsc-count {fig=s18-lsc-count width=0.9}
Số trận động đất mỗi năm trên toàn bộ Trái Đất, trung bình đã làm tròn của các năm từ 1990 đến 2019 [@usgs2026]. Khoảng 1500 trận có độ lớn từ 5 đến 5,9 và khoảng 140 trận từ 6 đến 6,9. Khoảng 14 trận có độ lớn từ 7 đến 7,9, và khoảng 1 trận có độ lớn từ 8 trở lên. Trục dọc là thang lôgarit.
:::

Thang đo của Richter không còn dùng được với những trận động đất lớn nhất. Trên độ lớn khoảng 7, các số đo của nó tăng chậm hơn năng lượng. Năm 1979 Thomas Hanks và Hiroo Kanamori định nghĩa độ lớn mômen, được tính từ kích thước của đứt gãy và độ trượt dọc theo nó [@hanks1979]. Nó lại là một lôgarit, và nó khớp với thang Richter cho các trận động đất cỡ trung bình. Ngày nay các bản tin báo độ lớn này.

::: check chk:lsc-earthquakes
1. Một máy ghi địa chấn chuẩn ở khoảng cách 100 km vẽ ra biên độ 25 mm. Tìm độ lớn.
2. So sánh một trận động đất độ lớn 5,5 với một trận độ lớn 3,5 theo biên độ và theo năng lượng.
3. Bao nhiêu trận động đất độ lớn 6 cho năng lượng của một trận động đất độ lớn 7?
4. Độ lớn tăng bao nhiêu khi năng lượng được nhân với 10?
:::
