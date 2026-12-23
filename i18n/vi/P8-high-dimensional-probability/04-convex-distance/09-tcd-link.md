---
title: "Bất đẳng thức Talagrand trong D4"
source: content/P8-high-dimensional-probability/04-convex-distance/09-tcd-link.md
source_hash: "b9fc3570"
translator: agent
reviewed_by: ""
---

## Các tích hữu hạn và đồ thị {#sec:tcd-d4-link link=D4}

Chương 7 của D4 chứng minh [[talagrand-inequality|bất đẳng thức Talagrand]] cho các tích hữu hạn (@thm:expo-talagrand). Ở đó [[convex-distance|khoảng cách lồi]] được định nghĩa là khoảng cách từ $0$ đến bao lồi của các vectơ sai khác, tức là @eq:tcd-hull ở đây. Phép quy nạp ở hai nơi là như nhau. Trong một tích hữu hạn, mọi hàm đều đo được, nên không cần @lem:tcd-measurable.

Các ứng dụng ở đó dành cho các [[certifiable-function|hàm có chứng chỉ]] (@def:expo-certifiable), chẳng hạn số cạnh của một đồ thị ngẫu nhiên hoặc độ dài của một dãy con tăng dài nhất. Với ví dụ thứ hai, @thm:expo-lis cho cùng cận với @cor:tcd-increasing. Một hàm có chứng chỉ nhận các giá trị nguyên, và $f(x) \ge s$ được chứng nhận bởi không quá $s$ tọa độ. Nếu hàm còn thay đổi không quá $1$ khi một tọa độ thay đổi thì @eq:tcd-weights đúng với $\alpha_i(x) = 1$ trên một chứng chỉ của giá trị $f(x)$. Vậy $\lvert \alpha(x) \rvert^2 \le f(x)$, và @prop:tcd-self bao hàm @thm:expo-certifiable.
