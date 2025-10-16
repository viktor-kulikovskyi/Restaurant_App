import kivy as kv
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from functools import partial
from kivy.lang import Builder
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.slider import Slider

kv.require("2.0.0")

essen_dict = {
    "Margherita": 8.50,
    "Carbonara": 10.00,
    "Caesar Salad": 7.50,
    "Burger": 12.00,
    "Schnitzel": 13.50,
    "Tiramisu": 5.00,
    "Käsespätzle": 7.00,
    "Gemüsesuppe": 5.50,
    "Hähnchen-Curry": 10.20,
    "Pizza Margherita": 6.50,
    "Pizza Salami": 7.20,
    "Cheeseburger ": 8.00,
}
essen_keys = essen_dict.keys()
essen_list = list(essen_keys)
tables_in_restaurant = {}


class MainWindow(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        background = Image(
            source="images\menu\main_window.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)


class EnterWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        background = Image(
            source="images\menu\main_window.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)

        layout = GridLayout()
        layout.cols = 3
        layout.spacing = 25
        layout.pos = (175, -200)

        for el in range(9):
            button = Button(
                text=f'Table {el+1}',
                size_hint=(None, None),
                size=(200, 50),
                pos=(100, 100 + el * 60)
            )
            button.bind(on_press=partial(self.on_button_press, el))
            layout.add_widget(button)

        self.add_widget(layout)

    def on_button_press(self, el, instance):
        print(f"Table {el+1} wurde ausgewählt")
        self.selected_table = el + 1
        tables_in_restaurant[self.selected_table] = Table(self.selected_table)
        self.manager.get_screen("table").selected_table = self.selected_table
        self.manager.current = "table"


class TableWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        background = Image(
            source="images\menu\menu.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)

        essen_order = GridLayout(
            cols=2,
            size_hint_y=None,
            pos_hint={"x": 0.05, "y": 0.3}
        )
        essen_order.bind(minimum_height=essen_order.setter("height"))

        for el in range(len(essen_dict)):
            essen_inside = GridLayout(
                cols=2,
                size_hint_y=None,
                height=80
            )

            essen_button = Button(
                text=f"{essen_list[el]}",
                size_hint=(None, None),
                size=(200, 50),
                pos=(100, 100 + el * 60)
            )

            essen_text = TextInput(
                multiline=False,
                hint_text="extra Wish",
                size_hint=(None, None),
                size=(200, 50)
                )
            essen_button.bind(on_press=partial(self.order_button, el, essen_text, essen_list[el]))
            essen_inside.add_widget(essen_button)
            essen_inside.add_widget(essen_text)

            essen_order.add_widget(essen_inside)
        self.add_widget(essen_order)

    def order_button(self, el, text_input, product, instance):
        if self.selected_table in tables_in_restaurant:
            product_wish = product + " " + text_input.text
            tables_in_restaurant[self.selected_table].order_per_table(product_wish)
            print(product_wish)


class ViewTableWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        background = Image(
            source="images\menu\main_window.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)

        layout = GridLayout()
        layout.cols = 3
        layout.spacing = 25
        layout.pos = (175, -200)

        for el in range(9):
            button = Button(
                text=f'Table {el+1}',
                size_hint=(None, None),
                size=(200, 50),
                pos=(100, 100 + el * 60)
            )
            button.bind(on_press=partial(self.on_button_press, el))
            layout.add_widget(button)

        self.add_widget(layout)

    def on_button_press(self, el, instance):
        print(f"Table {el+1} wurde ausgewählt")
        self.view_table = el + 1
        self.manager.get_screen("order").view_table = self.view_table
        self.manager.current = "order"
        self.manager.get_screen("change").view_table = self.view_table


class OrderWindow(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        background = Image(
            source="images\\menu\\table.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)

    def show_order(self):
        if self.view_table in tables_in_restaurant:
            print(tables_in_restaurant[self.view_table].show_order_table())

    def check(self):
        if self.view_table in tables_in_restaurant:
            print(tables_in_restaurant[self.view_table].get_bill())

    def popup_bill(self):
        try:
            show = PopupWindow()
            show_label = Label(
                text="\n".join(tables_in_restaurant[self.view_table].show_order_table()) +
                "\n\nIhre Bestelung ist geschloßen!",
                pos_hint={"y": 0.1}
                )
            show.add_widget(show_label)

            popup_window = Popup(
                title=f"Check: {tables_in_restaurant[self.view_table].get_bill()} Euro",
                content=show,
                size_hint=(None, None),
                size=(300, 300)
                )
            del tables_in_restaurant[self.view_table]
            popup_window.open()
        except KeyError:
            show = PopupWindow()
            show_label = Label(
                text="Ihre Bestellung wurde \nnicht gefunden.\nVielleicht wurde es nicht gemacht \noder nicht gefunden",
                pos_hint={"y": 0.2}
                )
            show.add_widget(show_label)

            popup_window = Popup(
                title="Keine Bestellung gefunden",
                content=show,
                size_hint=(None, None),
                size=(300, 300)
            )
            popup_window.open()


class ChangeOrder(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        background = Image(
            source="images\\menu\\table.jpg",
            allow_stretch=True,
            keep_ratio=False
            )
        self.add_widget(background)

    def add_button(self):
        order_layout = GridLayout()
        order_layout.cols = 3
        order_layout.spacing = 25
        order_layout.pos = (175, -200)

        try:
            orders = tables_in_restaurant[self.view_table].show_order_table()

            for el in range(len(tables_in_restaurant[self.view_table].show_order_table())):
                order_text = orders[el]
                order_button = Button(
                    text=order_text,
                    size_hint=(None, None),
                    size=(200, 50),
                    pos=(100, 100 + el * 60),
                )

                def remove_button(instance):
                    order_layout.remove_widget(instance)
                    if instance.text in orders:
                        orders.remove(instance.text)

                order_button.bind(on_press=remove_button)

                order_layout.add_widget(order_button)

            self.add_widget(order_layout)
        except KeyError:
            show = PopupWindow()
            show_label = Label(
                text="Der Tisch hat \nkeine Bestelung.\n\nBestellen sie die Produkte",
                pos_hint={"y": 0.2}
                )
            show.add_widget(show_label)
            popup_window = Popup(
                title="Tisch hat keine Bestellung",
                content=show,
                size_hint=(None, None),
                size=(300, 300)
            )
            popup_window.open()


class PopupWindow(Screen):
    pass


class WindowManager(ScreenManager):
    pass


bild = Builder.load_file("windowmanager.kv")


class Restaurant_menu(App):
    def build(self):
        return bild


class Table:
    def __init__(self, table_number):
        self.table_nubmer = table_number
        self.orders_from_table = []

    def order_per_table(self, order):
        self.orders_from_table.append(order)
        print(self.table_nubmer, self.orders_from_table)

    def show_order_table(self):
        return self.orders_from_table

    def get_bill(self):
        bill = []
        for order in self.orders_from_table:
            for key in essen_dict:
                if key in order:
                    bill.append(essen_dict[key])
            if "extra" in order:
                bill.append(1)
        return str(round(sum(bill), 2))


application = Restaurant_menu()


if __name__ == "__main__":
    application.run()
