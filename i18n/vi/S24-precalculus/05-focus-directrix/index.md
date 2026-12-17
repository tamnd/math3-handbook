---
title: "Tiêu điểm và đường chuẩn: vì sao một chiếc chảo phản xạ về một điểm"
source: content/S24-precalculus/05-focus-directrix/index.md
source_hash: "c01a6c81"
translator: agent
reviewed_by: ""
---

Một chiếc chảo vệ tinh trên mái nhà có đường kính 60 xentimét, và đáy của nó thấp hơn vành 9 xentimét. Tín hiệu từ vệ tinh đến dưới dạng một chùm tia song song, và chiếc chảo phải gửi mọi tia trong chùm đến một đầu thu nhỏ được giữ trên một cần đặt phía trước nó. Đầu thu phải đặt ở đâu? Chiếc chảo có phải có một hình dạng đặc biệt thì mới làm được việc này không, và vì sao đèn pin, kính thiên văn và đèn pha ô tô đều dùng cùng một hình dạng đó?

@fig:fdx-opening cho câu trả lời trên một mặt cắt. Chiếc chảo là một parabol, và mọi tia đi vào song song với trục của nó đều dội lại về một điểm $F$, tiêu điểm. Với chiếc chảo trên, $F$ cách đáy 25 xentimét, nằm khá xa phía ngoài vành. Chương này tìm điểm $F$ từ phương trình, chứng minh rằng mọi tia đều đi qua đó, rồi cho đường elip và đường hypebol một tiêu điểm và một đường thẳng của riêng chúng.

::: figure fig:fdx-opening {fig=s24-fdx-opening width=0.75}
Mặt cắt của một chiếc chảo. Các tia đi thẳng xuống, song song với trục (nét đứt), dội lại từ chiếc chảo và đều đi qua một điểm $F$, tiêu điểm.
:::

::: note {for=teachers}
@sec:fdx-parabola định nghĩa parabol bằng một tiêu điểm và một đường thẳng, đường chuẩn, và chứng minh rằng đường cong là $x^2 = 4fy$, parabol của S15 và của Chương 4. @sec:fdx-reflection chứng minh rằng tiếp tuyến tại một điểm $P$ là đường trung trực của đoạn nối $F$ với chân đường vuông góc hạ từ $P$ xuống đường chuẩn, và từ đó đọc ra tính chất phản xạ của chiếc chảo. Cùng ý tưởng đó với một ảnh đối xứng cho tính chất phản xạ của đường elip. @sec:fdx-eccentricity thay “các khoảng cách bằng nhau” bằng “các khoảng cách có tỉ số cố định $e$” và chứng minh rằng các đường cong là đường elip khi $e < 1$, parabol khi $e = 1$ và đường hypebol khi $e > 1$. @sec:fdx-ellipse-hyperbola tìm các đường chuẩn $x = \pm\frac{a}{e}$ của các đường elip và đường hypebol của Chương 4, và @sec:fdx-orbits áp dụng tất cả những điều này vào các hành tinh, sao chổi, phòng thì thầm và kính thiên văn. Có ba lỗi thường gặp. Học sinh đo khoảng cách đến đường chuẩn dọc theo một đường xiên thay vì theo phương vuông góc. Học sinh nhầm tiêu cự $f = \frac{1}{4a}$ của $y = ax^2$ với chính $a$. Và học sinh đặt các đường chuẩn của một đường elip tại $\pm ae$, chỗ các tiêu điểm, thay vì tại $\pm\frac{a}{e}$.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm tiêu điểm và đường chuẩn của một parabol từ phương trình của nó, và tìm phương trình từ một tiêu điểm và một đường chuẩn;
2. chứng minh rằng tiếp tuyến của một parabol tạo các góc bằng nhau với trục và với đường thẳng nối đến tiêu điểm, và dùng điều đó để thiết kế một chiếc chảo;
3. giải thích vì sao âm thanh phát ra từ một tiêu điểm của một căn phòng hình elip đến được tiêu điểm kia;
4. định nghĩa một đường cônic bằng một tiêu điểm, một đường chuẩn và một tâm sai $e$, và từ $e$ xác định đó là đường elip, parabol hay đường hypebol;
5. tìm tâm sai và các đường chuẩn của $\frac{x^2}{a^2} \pm \frac{y^2}{b^2} = 1$, và tính các điểm gần nhất và xa nhất của một quỹ đạo.

## Kiến thức cần có

Từ S12 bạn cần [[distance-formula|công thức khoảng cách]], [[perpendicular-bisector|đường trung trực]] của một đoạn thẳng, và [[reflection-in-a-line|phép đối xứng trục]]. Từ S7 bạn cần [[isosceles-triangle|tam giác cân]], và từ S16 cần [[foot-of-perpendicular|chân đường vuông góc]] và đường đi ngắn nhất dội lại từ một đường thẳng, @exr:iso-heron-reflection. Từ S15 bạn cần [[parabola|parabol]] ở [[vertex-form|dạng đỉnh]] và [[tangent-to-parabola|tiếp tuyến của parabol]]. Từ Chương 4, @sec:conic-sections, bạn cần [[ellipse|đường elip]] và [[hyperbola|đường hypebol]] cùng các [[focus-of-conic|tiêu điểm]] của chúng, các công thức của @thm:con-ellipse-equation và @thm:con-hyperbola-equation, và tiêu điểm của $y^2 = 4fx$ từ @ex:con-parabola-family.
