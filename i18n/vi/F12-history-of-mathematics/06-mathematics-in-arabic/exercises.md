---
title: Bài tập
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/exercises.md
source_hash: "29368998"
translator: agent
reviewed_by: ""
---

::: exercise exr:arab-reduce {level=1}
Đưa $3x^2 - 2x + 1 = 2x^2 + 4x - 4$ về một trong sáu loại bằng al-jabr và al-muqabala (@def:arab-jabr). Gọi tên mỗi bước, gọi tên loại, và tìm cả hai nghiệm bằng @prop:arab-rules.
:::

::: exercise exr:arab-third-kind {level=1 source=rosen1831}
Ví dụ của al-Khwarizmi cho loại thứ ba là $3x + 4 = x^2$ [@rosen1831, p. 12]. Kiểm tra rằng 4 là một nghiệm và tìm nghiệm kia. Sau đó chỉ ra rằng $x^2 = bx + c$ với $b, c > 0$ luôn có đúng một nghiệm dương.
:::

::: exercise exr:arab-four-terms {level=1}
Liệt kê bảy loại phương trình chứa cả bốn hạng tử $x^3$, $x^2$, $x$ và một số, mỗi loại có các hệ số dương ở hai vế của nó.
:::

::: exercise exr:arab-double-root {level=1}
Chỉ ra rằng $x^3 + 16 = 12x$ là trường hợp biên của @thm:arab-tusi. Phân tích $x^3 - 12x + 16$ thành nhân tử, và tìm cả ba nghiệm.
:::

::: exercise exr:arab-k24 {level=1}
Tính $k_{24}$ từ $k_{12}$ bằng @eq:arab-kashi-double. Sau đó tính chu vi trong $24\sqrt{120^2 - k_{24}^2}$ và chia nó cho đường kính 120. So sánh sai số với cận của @prop:arab-kashi-error.
:::

::: exercise exr:arab-third-figure {level=2 source=rosen1831}
Đưa ra một chứng minh bằng hình vẽ, theo kiểu của @thm:arab-two-roots, rằng nghiệm dương của $x^2 = bx + c$ là $\frac b2 + \sqrt{(b/2)^2 + c}$. Bắt đầu từ một hình vuông cạnh $x$, và cắt từ nó ra một hình chữ nhật có các cạnh $b$ và $x$.
:::

::: exercise exr:arab-two-roots-sum {level=2}
Cho $x_1 < x_2$ là hai nghiệm của $x^2 + c = bx$ trong @thm:arab-two-roots. Chứng minh $x_1 + x_2 = b$ và $x_1 x_2 = c$ từ quy tắc. Sau đó nói điều gì xảy ra với hình vẽ khi $c = b^2/4$.
:::

::: exercise exr:arab-khayyam-hyperbola {level=2}
Lấy $x^3 + 3 = 4x$. Dùng @thm:arab-tusi để chỉ ra rằng nó có hai nghiệm dương, và tìm chính xác cả hai nghiệm. Với mỗi nghiệm, cho điểm trên parabol $x^2 = py$ nằm trên đường hypebol của @prop:arab-khayyam-second.
:::

::: exercise exr:arab-squares-number {level=2 source=woepcke1851}
Cho $a, c > 0$. Chứng minh rằng $x^3 + c = ax^2$ có hai nghiệm dương, một nghiệm kép hoặc không có nghiệm dương nào, tùy theo $27c$ nhỏ hơn, bằng hoặc lớn hơn $4a^3$. Woepcke kể rằng những nhà hình học khác viết bằng tiếng Ả Rập đã làm việc từ giá trị lớn nhất của $(a - x)x^2$, và một văn bản mà ông thêm vào phát biểu giới hạn này [@woepcke1851, pp. xvii-xviii]. Kiểm tra trường hợp $x^3 + 32 = 6x^2$.
:::

::: exercise exr:arab-kashi-sexagesimal {level=2 source=hogendijk2007}
Với một chương trình và các phân số chính xác, đổi giá trị $6;16,59,28,1,34,51,46,14,50$ của al-Kashi sang một phân số thập phân [@hogendijk2007, p. 195]. Tìm hiệu của nó với $2\pi$, và so sánh hiệu đó với một đơn vị của vị trí thứ chín trong cơ số 60.
:::

::: exercise exr:arab-third-trinomial {level=3}
Cho $b, c > 0$, $p = \sqrt b$ và $q = c/b$. Chỉ ra rằng các nghiệm dương của $x^3 = bx + c$ là các số $x > 0$ sao cho $(x, x^2/p)$ nằm trên đường hypebol $y^2 = x(x + q)$. Sau đó chứng minh rằng $x^3 = bx + c$ có đúng một nghiệm dương.
:::

::: exercise exr:arab-count-split {level=3}
Mục 6.5 xếp các loại với $n = 4$ hạng tử theo số $k$ các hạng tử có mặt. Chứng minh rằng số các loại có đúng $k$ hạng tử là $\binom nk (2^{k-1} - 1)$. Sau đó lấy tổng theo $k$ bằng định lý nhị thức, và lại được @eq:arab-count.
:::

::: exercise exr:arab-iteration-rate {level=3}
Cho $r = \sin 1^\circ$ và cho $x_k$ là các phần tử lặp của @prop:arab-kashi-iteration. Chứng minh rằng $(x_{k+1} - r)/(x_k - r)$ dần tới $4r^2$. Tính $4r^2$, và so sánh nó với các sai số được cho ở Mục 6.8.
:::

::: exercise exr:arab-tusi-third-root {level=3}
Cho $c < 2m^3$ trong @thm:arab-tusi, và cho $u < v$ là hai nghiệm dương. Chứng minh rằng nghiệm thứ ba là $-(u + v)$, và rằng $u^2 + uv + v^2 = b$. Suy ra $v > m$ từ hai sự kiện này.
:::

::: exercise exr:arab-khayyam-errors {level=4 source=woepcke1851}
Woepcke viết rằng Khayyam bàn về số nghiệm dương với “une justesse parfaite”, trừ hai lỗi, và rằng ông không đếm các nghiệm âm [@woepcke1851, p. xvi]. Lấy $x^3 + c = bx$. Mô tả parabol và đường hypebol của @prop:arab-khayyam-second gặp nhau như thế nào với $x > 0$ trong mỗi trường hợp của @thm:arab-tusi. Sau đó giải thích vì sao một hình vẽ không có tính toán không thể phân biệt một nghiệm kép với hai nghiệm gần nhau.
:::
