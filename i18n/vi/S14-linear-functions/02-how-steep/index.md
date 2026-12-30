---
title: "Dốc đến mức nào? Hệ số góc từ các tam giác đồng dạng"
source: content/S14-linear-functions/02-how-steep/index.md
source_hash: "3ecdd238"
translator: agent
reviewed_by: ""
---

Một trường học xây hai đường dốc cho xe lăn. Đường dốc A lên cao 2 m trên một khoảng nằm ngang 5 m. Đường dốc B lên cao 3 m trên một khoảng nằm ngang 8 m. Đường dốc B lên cao hơn. Nó có dốc hơn không? @fig:slp-opening vẽ hai đường dốc trên cùng một lưới, với cùng một tỉ lệ.

::: figure fig:slp-opening {fig=s14-slp-opening width=0.85}
Hai đường dốc với cùng một tỉ lệ. Đường dốc A lên cao 2 m trên 5 m theo chiều ngang. Đường dốc B lên cao 3 m trên 8 m theo chiều ngang. Đường dốc B cao hơn, nhưng đường dốc A lên cao nhiều hơn với mỗi mét theo chiều ngang.
:::

Một cách so sánh công bằng là hỏi mỗi đường dốc lên cao bao nhiêu với mỗi mét theo chiều ngang. Đường dốc A lên cao $2 \div 5 = 0.4$ m với mỗi mét. Đường dốc B lên cao $3 \div 8 = 0.375$ m với mỗi mét. Vậy đường dốc A dốc hơn, dù đường dốc B cao hơn. Độ dốc không phải là độ cao. Nó là [[ratio|tỉ số]] giữa độ dời dọc cao và khoảng cách theo chiều ngang.

Chương này biến ý tưởng đó thành một con số cho mọi đường thẳng trong [[coordinate-plane|mặt phẳng tọa độ]]. Giữa hai điểm của một đường thẳng, ta đo độ dời dọc, tức là sự thay đổi độ cao, và độ dời ngang, tức là sự thay đổi theo chiều ngang. Thương của chúng là hệ số góc. Kết quả chính của chương là hệ số góc không phụ thuộc vào hai điểm mà ta chọn. Hai điểm bất kỳ của một đường thẳng cho cùng một hệ số góc. Phép chứng minh dùng các tam giác đồng dạng của S12. Với kết quả này, ta cũng giữ lời hứa của Chương 1: các điểm của một hàm số bậc nhất $y = mx + b$ nằm trên một đường thẳng, và hệ số góc của đường thẳng đó là $m$.

::: note {for=teachers}
Chương này định nghĩa độ dời dọc và độ dời ngang giữa hai điểm là hiệu các tọa độ, nên chúng có thể âm, và định nghĩa hệ số góc là thương của chúng. Chương chứng minh bằng tam giác đồng dạng rằng hệ số góc như nhau với mọi cặp điểm trên một đường thẳng không thẳng đứng. Sau đó chương chứng minh rằng đồ thị của $y = mx + b$ là một đường thẳng có hệ số góc $m$. Các phép chứng minh dùng hai sự kiện từ S12: các góc đồng vị tạo bởi các đường thẳng song song thì bằng nhau, và các tam giác đồng dạng có các cạnh tỉ lệ. Để chỉ ra rằng hai tam giác hệ số góc đồng dạng, chương dùng dấu hiệu có hai cặp góc bằng nhau. Các lỗi hay gặp là đổi chỗ độ dời dọc và độ dời ngang, mất một dấu khi lấy các điểm theo thứ tự khác, và cho một đường thẳng đứng hệ số góc 0. Người học cũng đánh giá độ dốc bằng độ cao, như ở phần mở đầu, và nghĩ rằng một đường thẳng dài hơn thì dốc hơn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm độ dời dọc, độ dời ngang và hệ số góc giữa hai điểm, từ tọa độ của chúng hoặc từ một lưới;
- giải thích vì sao thứ tự của hai điểm không làm thay đổi hệ số góc;
- chứng minh bằng tam giác đồng dạng rằng mọi cặp điểm trên một đường thẳng cho cùng một hệ số góc;
- chứng minh rằng đồ thị của $y = mx + b$ là một đường thẳng có hệ số góc $m$;
- phân biệt các đường thẳng có hệ số góc dương, âm và bằng 0, và giải thích vì sao một đường thẳng đứng không có hệ số góc;
- so sánh độ dốc của các đường thẳng từ hệ số góc của chúng;
- vẽ một đường thẳng từ một điểm của nó và hệ số góc, và đọc hệ số góc như một tỉ suất có đơn vị.

## Trước khi bắt đầu

Bạn cần [[ratio|tỉ số]] và [[equivalent-ratios|các tỉ số bằng nhau]] từ S9, Chương 1 và Chương 2, và [[unit-rate|tỉ suất đơn vị]] từ S9, Chương 3. Bạn cần [[proportional-relationship|quan hệ tỉ lệ thuận]] $y = kx$ từ S9, Chương 9. Bạn cần [[coordinate-plane|mặt phẳng tọa độ]] từ S10, Chương 11, và các phép tính với số âm từ S10. Từ S12, Chương 1, bạn cần các góc bằng nhau tạo bởi các đường thẳng song song, và từ S12, Chương 6, bạn cần tam giác đồng dạng. Từ Chương 1 của cuốn sách này, bạn cần [[linear-function|hàm số bậc nhất]] $y = mx + b$ và các bước bằng nhau của chúng.
