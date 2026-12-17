---
title: "Quỹ đạo, tiếng vọng và kính thiên văn"
source: content/S24-precalculus/05-focus-directrix/05-fdx-orbits.md
source_hash: "e9dcf17e"
translator: agent
reviewed_by: ""
---

Các tính chất phản xạ và tâm sai không chỉ là những sự kiện về các đường cong trên giấy. Các hành tinh chuyển động trên những đường elip, các sao chổi trên những đường elip, parabol và đường hypebol, và các kỹ sư xây dựng phòng ốc, gương và máy móc y tế dựa trên các tiêu điểm. Mục này tập hợp một số ứng dụng như vậy.

## Định luật thứ nhất của Kepler

Năm 1609, Johannes Kepler công bố kết quả của nhiều năm làm việc với các quan sát về Sao Hỏa [@oconnor1999ke]. Quỹ đạo của Sao Hỏa không phải là một đường tròn, như mọi người đã giả định từ thời Hy Lạp. Nó là một đường elip, với Mặt Trời ở một tiêu điểm. Kepler phát biểu điều tương tự cho mọi hành tinh, và đó là định luật thứ nhất của ông. Năm 1687, Isaac Newton chỉ ra rằng định luật này suy ra từ định luật hấp dẫn của ông [@oconnor2000n]. Một vật chuyển động dưới lực hút của Mặt Trời, và không chịu lực nào khác, sẽ đi trên một đường cônic có Mặt Trời ở một tiêu điểm. Chứng minh cần đến giải tích, nhưng kết quả thì có thể dùng ngay bây giờ.

Đường cônic đó là loại nào phụ thuộc vào tốc độ của vật. Một hành tinh hay một sao chổi quay trở lại chuyển động trên một đường elip. Một vật đủ nhanh để thoát khỏi Mặt Trời mãi mãi chuyển động trên một đường hypebol, và parabol là trường hợp biên giữa hai loại đó. Bảng liệt kê một số tâm sai.

| thiên thể | Sao Kim | Trái Đất | Mặt Trăng (quanh Trái Đất) | Sao Hỏa | Sao Thủy | Sao Diêm Vương | sao chổi Halley |
|---|---|---|---|---|---|---|---|
| $e$ | 0.007 | 0.017 | 0.055 | 0.093 | 0.206 | 0.249 | 0.967 |

Quỹ đạo của các hành tinh gần tròn. Theo bảng trong @sec:fdx-ellipse-hyperbola, ngay cả quỹ đạo của Sao Thủy cũng có $\frac{b}{a} = \sqrt{1 - 0.206^2} \approx 0.979$. Điều làm cho đường elip thấy được là vị trí của Mặt Trời, nằm cách tâm một khoảng $c = ae$.

## Gần nhất và xa nhất

::: proposition prop:fdx-perihelion (Các điểm gần nhất và xa nhất)
Một vật chuyển động trên một đường elip có bán trục lớn $a$ và tâm sai $e$, với Mặt Trời ở một tiêu điểm. Khoảng cách từ nó đến Mặt Trời nhỏ nhất tại một đầu của trục lớn, nơi khoảng cách bằng $a(1 - e)$, và lớn nhất tại đầu kia, nơi khoảng cách bằng $a(1 + e)$.
:::

::: proof
Đặt đường elip ở vị trí chuẩn với Mặt Trời tại $F_2 = (c, 0)$. Theo @thm:con-ellipse-equation, một điểm $(x, y)$ của đường elip cách $F_2$ một khoảng $a - ex$. Trên đường elip, $x$ chạy từ $-a$ đến $a$, nên khoảng cách này chạy từ $a - ea$ tại đỉnh $(a, 0)$ đến $a + ea$ tại đỉnh $(-a, 0)$.
:::

Với một hành tinh, các điểm này là điểm cận nhật và điểm viễn nhật, theo tiếng Hy Lạp là “gần Mặt Trời” và “xa Mặt Trời”. Tổng của hai khoảng cách là $2a$, độ dài của trục lớn.

::: example ex:fdx-earth (Quỹ đạo của Trái Đất)
Trái Đất có $a = 149.6$ triệu km và $e = 0.0167$. Ở điểm cận nhật, nó cách Mặt Trời $149.6 \times 0.9833 \approx 147.1$ triệu km, và ở điểm viễn nhật là $149.6 \times 1.0167 \approx 152.1$ triệu km. Điểm cận nhật rơi vào đầu tháng Một, giữa mùa đông ở bắc bán cầu. Vậy các mùa không đến từ sự thay đổi khoảng cách, vốn chỉ khoảng 3%; chúng đến từ độ nghiêng của trục Trái Đất.
:::

::: example ex:fdx-halley (Sao chổi Halley)
Sao chổi Halley có $a = 17.8$ đơn vị thiên văn (au), trong đó 1 au là khoảng cách trung bình từ Trái Đất đến Mặt Trời, và $e = 0.967$. Khoảng cách gần nhất của nó là $17.8 \times 0.033 \approx 0.59$ au, ở bên trong quỹ đạo của Sao Kim. Khoảng cách xa nhất của nó là $17.8 \times 1.967 \approx 35$ au, ở bên ngoài quỹ đạo của Sao Hải Vương. Định luật thứ ba của Kepler nói rằng chu kỳ tính theo năm là $a^{3/2}$ khi $a$ tính theo au, và $17.8^{3/2} \approx 75$ năm. @fig:fdx-orbits vẽ quỹ đạo này đúng tỉ lệ.
:::

::: figure fig:fdx-orbits {fig=s24-fdx-orbits width=0.55}
Quỹ đạo của sao chổi Halley vẽ đúng tỉ lệ, với Mặt Trời $S$ ở một tiêu điểm. Các đường tròn là quỹ đạo gần tròn của Trái Đất, Sao Mộc, Sao Thổ và Sao Hải Vương (bán kính 1, 5.2, 9.5 và 30.1 au). Sao chổi đi vào gần hơn Trái Đất và đi ra xa quá Sao Hải Vương.
:::

Edmond Halley dùng lý thuyết của Newton để chỉ ra rằng các sao chổi của các năm 1531, 1607 và 1682 là một thiên thể trên một đường elip, và ông dự đoán nó sẽ trở lại. Nó đã trở lại vào năm 1758, sau khi ông qua đời, đúng như ông đã nói.

Năm 2017, một kính thiên văn ở Hawaii tìm thấy một vật thể, nay gọi là 'Oumuamua, đã đi ngang qua Mặt Trời trên một đường hypebol với $e \approx 1.2$. Một vật trên một đường hypebol đi qua Mặt Trời một lần rồi rời đi vĩnh viễn. 'Oumuamua là vật thể đầu tiên được biết là đến từ bên ngoài hệ Mặt Trời.

## Phòng thì thầm

Một căn phòng có sàn hình elip và tường nhẵn có một tính chất lạ lùng. Một tiếng thì thầm ở một tiêu điểm có thể nghe thấy ở tiêu điểm kia, cách xa nhiều mét, trong khi những người đứng ở giữa không nghe thấy gì. @prop:fdx-ellipse-reflection giải thích một nửa điều này: mọi tia âm từ $F_1$ chạm vào tường đều được phản xạ đến $F_2$, như trong @fig:fdx-gallery. Định nghĩa của đường elip giải thích nửa còn lại. Mọi đường đi như vậy đều có độ dài $PF_1 + PF_2 = 2a$, nên mọi tiếng vọng mất cùng một thời gian và đến cùng lúc, và chúng cộng lại thành một âm thanh rõ ràng.

::: figure fig:fdx-gallery {fig=s24-fdx-gallery width=0.6}
Một căn phòng hình elip với các tiêu điểm $F_1$ và $F_2$. Âm thanh từ $F_1$ chạm vào tường tại nhiều điểm, và mọi tiếng vọng đều đi đến $F_2$. Mọi đường đi đều có cùng độ dài $2a$.
:::

::: example ex:fdx-gallery-room (Đứng ở đâu)
Một căn phòng hình elip dài 30 m và rộng 18 m. Khi đó $a = 15$ và $b = 9$, nên $c = \sqrt{225 - 81} = 12$. Hai người nói chuyện nên đứng trên trục dài, cách tâm 12 m, tức là cách các bức tường ở hai đầu 3 m. Mọi tiếng vọng đều đi quãng đường $2a = 30$ m. Với tốc độ 340 m mỗi giây, quãng đường này mất khoảng $0.09$ giây, như nhau với mọi tiếng vọng.
:::

Cùng ý tưởng đó được dùng trong y học. Một máy tán sỏi phá vỡ sỏi thận mà không cần phẫu thuật. Nó tạo ra một sóng xung kích tại một tiêu điểm của một mặt phản xạ có hình nửa đường elip quay quanh trục của nó. Bệnh nhân nằm sao cho viên sỏi ở đúng tiêu điểm kia, nơi mọi sóng phản xạ gặp nhau, trong khi các mô trên đường đi chỉ nhận một phần yếu của sóng.

## Chảo ăng-ten và kính thiên văn

Một vệ tinh truyền hình ở cách xa khoảng 36 000 km. Trên bề rộng của một chiếc chảo, các tia từ vệ tinh là song song, nên một chiếc chảo parabol có trục hướng về vệ tinh sẽ gom chúng lại ở tiêu điểm, theo @thm:fdx-reflection. Một kính thiên văn vô tuyến hoạt động theo cùng cách, với một chiếc chảo có đường kính lên tới hàng trăm mét. Một bếp năng lượng mặt trời dùng một gương parabol để đưa ánh nắng đến một chiếc nồi đặt ở tiêu điểm. Một chiếc đèn pin hay một chiếc đèn pha dùng điều đó theo chiều ngược lại, với bóng đèn ở tiêu điểm.

Một kính thiên văn quang học lớn thường dùng hai gương. Trong thiết kế của Laurent Cassegrain, từ năm 1672, ánh sáng từ một ngôi sao rơi vào một gương parabol lớn và hướng về tiêu điểm $F$ của nó. Trước khi đến đó, nó chạm vào một gương lồi nhỏ có hình một đường hypebol, có một tiêu điểm tại $F$. Một tia nhắm vào một tiêu điểm của một đường hypebol được phản xạ về phía tiêu điểm kia. Điểm đó được đặt phía sau một lỗ ở giữa gương lớn, nơi đặt mắt hoặc máy ảnh. Hai gương gấp một kính thiên văn dài vào trong một ống ngắn.

::: check chk:fdx-orbits
1. Sao Thủy có $a = 57.9$ triệu km và $e = 0.206$. Tìm các khoảng cách gần nhất và xa nhất của nó đến Mặt Trời.
2. Một phòng thì thầm dài 26 m và rộng 10 m. Hai người nên đứng ở đâu?
3. Một sao chổi chuyển động trên một parabol quanh Mặt Trời. Nó có quay trở lại không?
:::
