


class TestDataDictionary:
    data_dictionary = {}

    @classmethod
    def setup_class(cls):
        cls.data_dictionary["A"] = 1
        cls.data_dictionary["B"] = 2

    def test_check_first_element(self):
        assert self.data_dictionary["A"] == 1

    def test_check_second_element(self):
        assert self.data_dictionary["B"] == 2



TestDataDictionary.setup_class()
print(TestDataDictionary.data_dictionary)
print(5==5)
