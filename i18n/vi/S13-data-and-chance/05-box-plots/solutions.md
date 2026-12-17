---
title: Lời giải
source: content/S13-data-and-chance/05-box-plots/solutions.md
source_hash: "90fdbc86"
translator: agent
reviewed_by: ""
---

::: answer chk:box-five
1. Theo thứ tự: 1, 3, 5, 7, 8, 9, 12. Số trung vị là 7, nửa dưới 1, 3, 5 cho $Q_1 = 3$, và nửa trên 8, 9, 12 cho $Q_3 = 9$. Bộ năm số tóm tắt là 1, 3, 7, 9, 12.
2. Số trung vị là $(7 + 9) \div 2 = 8$. Nửa dưới 4, 6, 6, 7 cho $Q_1 = 6$, và nửa trên 9, 10, 11, 15 cho $Q_3 = (10 + 11) \div 2 = 10.5$. Bộ năm số tóm tắt là 4, 6, 8, 10.5, 15.
3. Mỗi độ dài được nhân với 10, nên theo @prop:box-scale, bộ năm số tóm tắt là 120, 150, 180, 220, 300 mm.
4. Khoảng biến thiên là $20 - 3 = 17$, và khoảng tứ phân vị là $14 - 8 = 6$.
:::

::: answer chk:box-plots
1. Bộ năm số tóm tắt là 12, 20, 26, 35, 50. Khoảng tứ phân vị là $35 - 20 = 15$.
2. Khoảng một phần tư số giá trị nằm từ 12 đến 20, và khoảng ba phần tư nằm từ 20 đến 50.
3. Không. Mỗi râu chứa khoảng một phần tư số giá trị. Các giá trị trong râu phải trải rộng hơn.
4. Không. Trong @fig:box-same, không có giá trị nào của dữ liệu A xuất hiện nhiều lần hơn giá trị khác, còn dữ liệu B có hai mốt là 2 và 8. Thế nhưng hai biểu đồ hộp giống nhau.
:::

::: answer chk:box-outliers
1. Khoảng tứ phân vị là 6, và $1.5 \times 6 = 9$. Các ngưỡng là $10 - 9 = 1$ và $16 + 9 = 25$.
2. Các giá trị 0 và 30. Các giá trị 3 và 24 nằm trong các ngưỡng.
3. Số trung vị là 6.5, $Q_1 = 5.5$ và $Q_3 = 8.5$. Khoảng tứ phân vị là 3, và các ngưỡng là 1 và 13. Giá trị 30 là giá trị ngoại lai, và râu phải dừng ở 9.
4. Khi đó $Q_1 = Q_3$, và cả hai ngưỡng đều bằng số này. Mọi giá trị khác số đó đều là giá trị ngoại lai.
:::

::: answer chk:box-compare
1. Nhóm Q có số trung vị lớn hơn, 22 so với 18. Nhóm Q cũng có khoảng tứ phân vị lớn hơn, $26 - 15 = 11$ so với $21 - 14 = 7$.
2. Số trung vị của Q, 22, lớn hơn $Q_3$ của P, 21. Vậy ít nhất một nửa số giá trị của Q lớn hơn 21.
3. Trên hai thang đo khác nhau, cùng một chỗ trên trang giấy ứng với những giá trị khác nhau, nên mắt so sánh sai.
4. Chẳng hạn: “Hai nhóm có cùng trung tâm, nhưng các giá trị của nhóm thứ hai phân tán hơn.”
:::

::: solution exr:box-five-odd
Theo thứ tự: 9, 11, 13, 14, 17, 19, 20, 22, 25. Số trung vị là giá trị thứ năm, 17. Nửa dưới 9, 11, 13, 14 cho $Q_1 = (11 + 13) \div 2 = 12$. Nửa trên 19, 20, 22, 25 cho $Q_3 = (20 + 22) \div 2 = 21$. Bộ năm số tóm tắt là 9, 12, 17, 21, 25.
:::

::: solution exr:box-five-even
Theo thứ tự: 26, 28, 29, 30, 31, 33, 35, 38, 40, 45. Số trung vị là $(31 + 33) \div 2 = 32$. Nửa dưới 26, 28, 29, 30, 31 cho $Q_1 = 29$, và nửa trên 33, 35, 38, 40, 45 cho $Q_3 = 38$. Bộ năm số tóm tắt là 26, 29, 32, 38, 45.
:::

::: solution exr:box-draw-one
Vẽ một thang đo từ 5 đến 30 với các bước đều nhau. Phía trên nó, vẽ một hộp từ 12 đến 21 với một đoạn thẳng cắt ngang tại 17. Vẽ một râu từ 9 đến 12 và một râu từ 21 đến 25. Râu phải dài hơn râu trái một chút.
:::

::: solution exr:box-read
Bộ năm số tóm tắt là 4, 9, 11, 15, 24. Khoảng biến thiên là $24 - 4 = 20$, và khoảng tứ phân vị là $15 - 9 = 6$.
:::

::: solution exr:box-fences-find
Khoảng tứ phân vị là 8, và $1.5 \times 8 = 12$. Các ngưỡng là $20 - 12 = 8$ và $28 + 12 = 40$. Các giá trị ngoại lai sẽ là 6, nhỏ hơn 8, và 41, lớn hơn 40. Các giá trị 9 và 39 nằm trong các ngưỡng.
:::

::: solution exr:box-grams
Một gam là 0.001 kg, nên theo @prop:box-scale, mỗi số được nhân với 0.001. Bộ năm số tóm tắt là 0.15, 0.18, 0.2, 0.23, 0.26 kg.
:::

::: solution exr:box-true-false
1. Đúng. Hộp đi từ $Q_1$ đến $Q_3$, và khoảng một nửa số giá trị nằm giữa hai tứ phân vị.
2. Sai. Mỗi râu chứa khoảng một phần tư số giá trị. Râu dài hơn có các giá trị trải rộng hơn.
3. Sai. Đoạn thẳng nằm tại số trung vị.
:::

::: solution exr:box-outliers-data
Theo thứ tự: 2, 12, 15, 16, 17, 18, 18, 19, 20, 21, 35. Số trung vị là giá trị thứ sáu, 18. Nửa dưới 2, 12, 15, 16, 17 cho $Q_1 = 15$, và nửa trên 18, 19, 20, 21, 35 cho $Q_3 = 20$. Bộ năm số tóm tắt là 2, 15, 18, 20, 35.

Khoảng tứ phân vị là 5, và $1.5 \times 5 = 7.5$. Các ngưỡng là $15 - 7.5 = 7.5$ và $20 + 7.5 = 27.5$. Vậy 2 và 35 là các giá trị ngoại lai.

Trong biểu đồ hộp, hộp đi từ 15 đến 20 với số trung vị tại 18. Râu trái đi từ 12 đến 15, và râu phải từ 20 đến 21. Các giá trị 2 và 35 là những chấm riêng.
:::

::: solution exr:box-make-two
Chẳng hạn 1, 3, 5, 5, 6, 7, 7, 9, 12 và 1, 4, 4, 4, 6, 8, 8, 8, 12. Trong cả hai bộ, số trung vị là giá trị thứ năm, 6. Các nửa dưới 1, 3, 5, 5 và 1, 4, 4, 4 đều có số trung vị 4, và các nửa trên 7, 7, 9, 12 và 8, 8, 8, 12 đều có số trung vị 8.
:::

::: solution exr:box-typo
Với 25 thay cho 35, dữ liệu theo thứ tự là 2, 12, 15, 16, 17, 18, 18, 19, 20, 21, 25. Số trung vị và các tứ phân vị vẫn là 18, 15 và 20. Chỉ có giá trị lớn nhất thay đổi, từ 35 thành 25. Các ngưỡng vẫn là 7.5 và 27.5, nên 25 không phải giá trị ngoại lai, còn 2 vẫn là giá trị ngoại lai. Trong biểu đồ hộp, râu phải bây giờ đi từ 20 đến 25, và không còn chấm nào ở bên phải.
:::

::: solution exr:box-tests
Số trung vị của lớp 8A, 61, lớn hơn số trung vị của lớp 8B, 58, một chút. Điểm của lớp 8A phân tán hơn nhiều: khoảng tứ phân vị của lớp này là 18 so với 7, và khoảng biến thiên là 53 so với 37. Hộp của lớp 8B, từ 55 đến 62, nằm bên trong hộp của lớp 8A, từ 52 đến 70, nên hai nửa ở giữa chồng lên nhau rất nhiều.
:::

::: solution exr:box-plants
1. Với nhóm có bón phân, số trung vị là 28, $Q_1 = (22 + 25) \div 2 = 23.5$ và $Q_3 = (31 + 33) \div 2 = 32$. Bộ năm số tóm tắt là 18, 23.5, 28, 32, 35. Khoảng tứ phân vị là 8.5, và $1.5 \times 8.5 = 12.75$, nên các ngưỡng là 10.75 và 44.75. Không có giá trị ngoại lai.

    Với nhóm không bón phân, số trung vị là 20, $Q_1 = (15 + 17) \div 2 = 16$ và $Q_3 = (24 + 25) \div 2 = 24.5$. Bộ năm số tóm tắt là 12, 16, 20, 24.5, 40. Khoảng tứ phân vị là 8.5, nên các ngưỡng là 3.25 và 37.25. Giá trị 40 là giá trị ngoại lai.
2. Vẽ cả hai biểu đồ hộp phía trên một thang đo từ 10 đến 40. Với các cây không bón phân, râu phải dừng ở 25, và 40 là một chấm riêng.
3. Số trung vị của các cây có bón phân, 28, lớn hơn $Q_3$ của các cây không bón phân, 24.5. Vậy ít nhất một nửa số cây có bón phân cao hơn 24.5 cm. Thực tế có 7 trong 9 cây như vậy, trong khi chỉ có 2 cây không bón phân cao hơn mức đó.
:::

::: solution exr:box-count
Mỗi phần chứa khoảng một phần tư của 40 học sinh, tức khoảng 10 học sinh. Khoảng 10 học sinh cần hơn 12 phút, và khoảng 10 học sinh cần từ 10 đến 12 phút. Khoảng ba phần tư, tức 30 học sinh, cần hơn 7 phút.
:::

::: solution exr:box-shape
Râu trái và hộp ngắn, còn râu phải, từ 12 đến 30, thì dài. Dữ liệu lệch phải: phần lớn các giá trị nhỏ, và một vài giá trị lớn trải ra xa. Như ở Chương 3, các giá trị lớn kéo số trung bình cộng lên, nên ta đoán số trung bình cộng lớn hơn số trung vị.
:::

::: solution exr:box-cities
Cả hai thành phố đều có số trung vị 25 độ. Ở thành phố X, khoảng tứ phân vị là $27 - 22 = 5$ và khoảng biến thiên là $31 - 18 = 13$. Ở thành phố Y, hai số đó là $30 - 19 = 11$ và $38 - 10 = 28$. Nhiệt độ của thành phố X thay đổi ít hơn nhiều, nên Leo muốn sống ở thành phố X hơn.
:::

::: solution exr:box-iqr-zero
Nửa dưới 5, 5, 5, 5 cho $Q_1 = 5$, số trung vị là 5, và nửa trên 5, 5, 5, 9 cho $Q_3 = 5$. Bộ năm số tóm tắt là 5, 5, 5, 5, 9. Khoảng tứ phân vị là 0, nên cả hai ngưỡng đều là 5, và giá trị 9 là giá trị ngoại lai. Theo một nghĩa nào đó, câu trả lời này hợp lý: 9 là giá trị duy nhất khác các giá trị còn lại. Nhưng quy tắc cũng sẽ đánh dấu 6 là giá trị ngoại lai. Khi nửa ở giữa hoàn toàn không phân tán, quy tắc không còn là một chỉ dẫn tốt.
:::

::: solution exr:box-metres
Một xăng-ti-mét là 0.01 m, nên theo @prop:box-scale, mỗi số được nhân với 0.01. Bộ năm số tóm tắt là 1.28, 1.42, 1.52, 1.63, 1.82 m. Các ngưỡng của lớp 7A tính bằng xăng-ti-mét là 110.5 và 194.5, nên tính bằng mét chúng là 1.105 và 1.945. Không có lần bật nào là giá trị ngoại lai, dù tính bằng mét hay bằng xăng-ti-mét, đúng như @prop:box-units cho biết.
:::

::: hint exr:box-five-unique
Gọi các giá trị theo thứ tự là $a, b, c, d, e$. Những giá trị nào trong số đó là năm con số, hoặc cho ta năm con số?
:::

::: solution exr:box-five-unique
Gọi các giá trị theo thứ tự là $a, b, c, d, e$. Giá trị nhỏ nhất là $a = 2$, giá trị lớn nhất là $e = 12$, và số trung vị là giá trị thứ ba, $c = 7$. Nửa dưới là $a, b$, nên $Q_1 = (2 + b) \div 2 = 4$, và $b = 6$. Nửa trên là $d, e$, nên $Q_3 = (d + 12) \div 2 = 10$, và $d = 8$. Vậy dữ liệu phải là 2, 6, 7, 8, 12. Với 5 giá trị, năm con số xác định mọi giá trị, nên hai bộ dữ liệu khác nhau gồm 5 giá trị không bao giờ có cùng một biểu đồ hộp. Chứng minh của @prop:box-same-plot cần nhiều giá trị hơn.
:::

::: hint exr:box-half-inside
Tứ phân vị dưới là số trung vị của nửa dưới. Có bao nhiêu giá trị của nửa dưới không nhỏ hơn $Q_1$? Hãy dùng chứng minh của @prop:box-median-above.
:::

::: solution exr:box-half-inside
Giả sử nửa dưới và nửa trên mỗi nửa có $h$ giá trị. Như trong chứng minh của @prop:box-median-above, ít nhất một nửa số giá trị của nửa dưới, tức ít nhất $\dfrac{h}{2}$ giá trị, không nhỏ hơn số trung vị $Q_1$ của nó. Các giá trị này cũng không lớn hơn số trung vị của dữ liệu, mà số trung vị này không lớn hơn $Q_3$. Tương tự, ít nhất $\dfrac{h}{2}$ giá trị của nửa trên không lớn hơn $Q_3$, và chúng không nhỏ hơn số trung vị, nên không nhỏ hơn $Q_1$. Gộp lại, ít nhất $h$ giá trị nằm từ $Q_1$ đến $Q_3$.

Khi số giá trị $n$ chẵn, $h = \dfrac{n}{2}$, tức một nửa số giá trị. Khi $n$ lẻ, $h = \dfrac{n - 1}{2}$, và bản thân số trung vị cũng nằm từ $Q_1$ đến $Q_3$. Khi đó ít nhất $\dfrac{n + 1}{2}$ giá trị nằm ở đó, nhiều hơn một nửa.

Một giá trị nằm từ $Q_1$ đến $Q_3$ không bao giờ là giá trị ngoại lai, vì ngưỡng dưới không lớn hơn $Q_1$ và ngưỡng trên không nhỏ hơn $Q_3$. Vậy ít nhất một nửa số giá trị không phải giá trị ngoại lai, và nhiều nhất một nửa có thể là giá trị ngoại lai.
:::

::: hint exr:box-mean-outside
Hãy lấy nhiều giá trị bằng nhau và một giá trị nằm rất xa.
:::

::: solution exr:box-mean-outside
Lấy 1, 1, 1, 1, 1, 1, 1, 100. Nửa trên là 1, 1, 1, 100, nên $Q_3 = 1$, và cả hộp nằm tại 1. Số trung bình cộng là $107 \div 8$, xấp xỉ 13.4, lớn hơn $Q_3$. Một giá trị lớn kéo số trung bình cộng ra xa về bên phải hộp.

Số trung vị không bao giờ nằm ngoài hộp. Như ở Chương 4, $Q_1 \leq$ số trung vị $\leq Q_3$, vì các tứ phân vị là số trung vị của các giá trị nằm dưới và nằm trên nó.
:::
