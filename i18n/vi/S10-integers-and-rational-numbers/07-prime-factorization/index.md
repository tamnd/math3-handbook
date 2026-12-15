---
title: "Mọi số đều là tích của các số nguyên tố"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/index.md
source_hash: "635353f9"
translator: agent
reviewed_by: ""
---

Ana và Ben mỗi bạn tách số 360 thành các thừa số nhỏ hơn. Ana bắt đầu với $360 = 36 \times 10$. Ben bắt đầu với $360 = 8 \times 45$. Hai bạn tiếp tục tách mỗi thừa số thành hai thừa số nhỏ hơn, cho đến khi không thừa số nào tách được nữa. Hai hình vẽ của hai bạn trông khác nhau, như trong @fig:prm-opening. Nhưng ở cuối cả hai hình là cùng các số: ba số 2, hai số 3 và một số 5. Đây có phải là may mắn không? Một người thứ ba, với một cách tách thứ ba, có lại được đúng các số đó không?

::: figure fig:prm-opening {fig=s10-prm-opening width=0.9}
Hai cách tách 360. Cây của Ana bắt đầu với $36 \times 10$, và cây của Ben bắt đầu với $8 \times 45$. Cả hai đều kết thúc với các số nguyên tố 2, 2, 2, 3, 3 và 5.
:::

Câu trả lời là có, và đó là một trong những sự kiện quan trọng nhất về các số tự nhiên. Mọi số tự nhiên lớn hơn 1 là tích của các số nguyên tố theo đúng một cách. Các số nguyên tố là những viên gạch xây nên các số tự nhiên, như các nguyên tử là những viên gạch xây nên vật chất. Chương này nhắc lại các số nguyên tố, chỉ cách tách một số thành các số nguyên tố, giải thích vì sao kết quả luôn như nhau, và dùng kết quả đó để tìm mọi ước của một số.

::: note {for=teachers}
Chương này nói về các số tự nhiên, không nói về các số âm. Nó chuẩn bị cho Chương 8, nơi ước chung lớn nhất và bội chung nhỏ nhất được tìm từ phân tích ra thừa số nguyên tố, và Chương 9, nơi các phân số được đưa về dạng tối giản. Cách kiểm tra số nguyên tố, “thử các số nguyên tố $p$ với $p \times p \le n$”, có một lý do ngắn, và học sinh nên được thấy lý do đó. Tính duy nhất của phân tích ra thừa số nguyên tố được phát biểu và sử dụng. Chương này chứng minh nó từ một sự kiện về số nguyên tố mà chương phát biểu không chứng minh, và chương chỉ ra một thế giới nhỏ các số mà ở đó tính duy nhất không đúng. Điều này cho thấy rõ tính duy nhất là một sự kiện phải chứng minh, không phải một điều hiển nhiên. Các lỗi hay gặp là coi 1 là số nguyên tố, coi mọi số lẻ là số nguyên tố, và dừng một cây thừa số ở một số như 9 hay 15.
:::

## Mục tiêu

Sau chương này bạn có thể:

- xét xem một số có phải là số nguyên tố không bằng cách thử các số nguyên tố $p$ mà $p \times p$ không lớn hơn số đó;
- phân tích một số ra thừa số nguyên tố bằng cây thừa số hoặc bằng cách chia liên tiếp cho số nguyên tố nhỏ nhất;
- viết các thừa số nguyên tố lặp lại thành lũy thừa, như $360 = 2^3 \times 3^2 \times 5$;
- giải thích vì sao phân tích ra thừa số nguyên tố của một số là như nhau với mọi cây thừa số, và đưa ra một thế giới các số mà ở đó điều này không đúng;
- tìm mọi ước của một số, đếm chúng, và xét xem một số có phải là số chính phương không, từ phân tích ra thừa số nguyên tố của nó.

## Trước khi bắt đầu

Bạn cần phép nhân và phép chia các số tự nhiên, và các từ thừa số, ước, bội, số nguyên tố và hợp số, từ những cuốn sách trước. Trong chương này, “số” có nghĩa là số tự nhiên, trừ khi bài viết nói khác.
