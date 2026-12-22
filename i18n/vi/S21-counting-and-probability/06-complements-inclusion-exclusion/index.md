---
title: "Đếm những gì bạn không muốn: phần bù và nguyên lý bao hàm và loại trừ"
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/index.md
source_hash: "f1cd9f5d"
translator: agent
reviewed_by: ""
---

Năm người bạn Ana, Ben, Chi, Dan và Eva chơi trò Ông già Noel bí mật. Mỗi người viết một cái tên lên một tấm thẻ, năm tấm thẻ được bỏ vào một chiếc mũ, và mỗi người rút một tấm thẻ. Sau đó mỗi người mua một món quà nhỏ cho người có tên trên thẻ. Lần rút thất bại khi một người rút được tấm thẻ có tên của chính mình. Có $5! = 120$ cách rút các tấm thẻ. Có bao nhiêu cách trong số đó không thất bại?

::: figure fig:inx-opening {fig=s21-inx-opening width=0.9}
Một lần rút thẻ của trò Ông già Noel bí mật. Một mũi tên đi từ mỗi người đến cái tên trên thẻ của người đó. Trong lần rút này, không ai có tên của chính mình, nên lần rút không thất bại.
:::

Đếm trực tiếp thì khó. Ta muốn các lần rút mà Ana không có thẻ Ana, và Ben không có thẻ Ben, và cứ thế cho cả năm người. Mỗi chữ “không” loại đi một số lần rút, nhưng các lần rút bị loại chồng lên nhau. Một lần rút có thể thất bại vì Ana và vì Ben cùng một lúc. Chương này đưa ra hai công cụ cho những phép đếm như vậy. Công cụ thứ nhất đếm các trường hợp mà ta không muốn và trừ chúng khỏi tất cả các trường hợp. Công cụ thứ hai, nguyên lý bao hàm và loại trừ, đếm một hợp của các tập chồng lên nhau, mà không có trường hợp nào bị đếm hai lần. Ở cuối chương, hai công cụ cùng nhau cho đáp số: 44 trong 120 lần rút không thất bại.

::: note {for=teachers}
@sec:inx-complement đếm phần bù của một tập và lấy toàn bộ trừ đi nó. Mục này cũng chỉ ra lỗi thường gặp là đếm hai lần, với các bộ bài trên tay, và hai cách chữa lỗi đó. @sec:inx-two vẽ các biểu đồ Venn và chứng minh quy tắc cho hợp của hai tập. @sec:inx-three chứng minh quy tắc cho ba tập bằng cách đếm số lần mỗi phần tử được đếm, rồi phát biểu và chứng minh nguyên lý bao hàm và loại trừ cho một số tập bất kỳ. @sec:inx-derange dùng nguyên lý này để đếm các hoán vị không điểm bất động, tức là các lần rút thẻ Ông già Noel bí mật không thất bại. Lỗi thường gặp của chương là đếm một trường hợp hai lần. Hãy yêu cầu học sinh chỉ ra một đối tượng mà phương pháp của các em tạo ra theo hai cách. Nếu các em tìm được một đối tượng như vậy, phương pháp đó đếm thừa.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. đếm các đối tượng bạn muốn bằng tất cả các đối tượng trừ đi các đối tượng bạn không muốn;
2. tìm một đối tượng mà một phương pháp đếm hai lần, và sửa phương pháp đó;
3. vẽ một biểu đồ Venn của hai hoặc ba tập và điền số phần tử của mỗi miền;
4. đếm một hợp của hai hoặc ba tập bằng nguyên lý bao hàm và loại trừ;
5. đếm các hoán vị không điểm bất động của $n$ đối tượng, và các hoán vị có một số cho trước các đối tượng ở đúng chỗ của chúng.

## Những gì bạn cần

Từ Chương 1, bạn cần [[multiplication-principle]] và [[addition-principle]], cùng với các [[school-subset|tập con]] của một tập. Từ Chương 2, bạn cần [[n-factorial|giai thừa]] $n!$, và từ Chương 3 là các [[binomial-coefficient-school|hệ số nhị thức]] $\binom{n}{k}$. Một chứng minh trong @sec:inx-three dùng [[binomial-theorem-school|định lý nhị thức]] của Chương 5. Từ S13, Chương 7, bạn cần [[complementary-event|biến cố đối]] của một biến cố, “không A”, với xác suất $1 - P(A)$. Chương này dùng cùng ý tưởng đó cho các số đếm.
