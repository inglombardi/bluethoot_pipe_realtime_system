"""
@author: Nicola Lombardi - HW Baseband - Telit Cinterion
SCRIPT     DOCUMENTATION  (RELEASE 1.0) - SUBROUTINE FOR PERTURBATION TASK & Statistics
"""
import os
import pandas as pd
####################################################################################################################
# ---------- Logic constants
####################################################################################################################
high_state = 1
low_state = 0
####################################################################################################################
# ---------- Time constants
####################################################################################################################
N_min_in_1_hour = 60
N_sec_in_1_min = 60
N_sec_in_1_hour = N_sec_in_1_min * N_min_in_1_hour # 3600
####################################################################################################################


####################################################################################################################
# --------- Display subroutines
####################################################################################################################

def display_array(list_resp):
  for el in list_resp:
    print(el)

def display_dict(d):
  """
  :param d: dict
  :return: null
  """
  for t in d.items():
    print(t)

def display_formatted_dict(d):
  """
  :param d: self.__dict__
  :return: null
  """
  for key, val in d.items():  # for each tuple
    print(f"{key}: {val}")

def describe_obj(d):
  """
  :param d: self.__dict__
  :return: dict converted into macro string
  """
  print(" sono qui _____________")
  return '\n'.join(f"{key}: {val}" for key, val in d.items())


def display_status_msg(string):
  print("*****************************************************************************************")
  print(f"\t\t\t\t\t\t\t*****{string}*****")
  print("*****************************************************************************************")

####################################################################################################################
# --------- Operating systems subroutines
####################################################################################################################
def adjust_path(p='C:\\Users\\NicolaLo\\OneDrive - Telit Communications PLC\\Documents\\Python Scripts\\Machine_Learning_training\\classifier/mnist_data.csv'):
  return p.replace("\n", "/")

def adjust_path_level(p, level=1):
  # delete inconsistent char
  p = os.path.normpath(p)
  folders = p.split(os.path.sep) # num_levels = len(folders)
  if level > 0 and level <= len(folders):
    new_path = os.path.join(*folders[:-level])
    return new_path
  else:
    print("Chosen level is NaN.")
    return p


dataset_name = 'mnist_data.csv'

def path_processing():
  absolute_path = os.path.abspath(os.path.dirname(dataset_name)) # obtain path
  #print(f"1) Absolute path -> {absolute_path}")
  absolute_path = adjust_path(absolute_path) # adjust path
  #print(f"2) Absolute adjusted path -> {absolute_path}")
  absolute_path = adjust_path_level(absolute_path,1) # adjust level
  #print(f"3) Level adjusted path -> {absolute_path}")
  correct_path = absolute_path + "" + dataset_name # add dataset name
  #print(f"4) Path for {dataset_name}: absolute correct path -> {correct_path}")
  return correct_path

def generate_dataframe(csv_dataset_name):
  df = pd.read_csv(csv_dataset_name)
  print(df)
  return df


def obtain_size(df):
  return df.shape


def iter_type_casting(list_to_use, type_to_obtain):
  """

  :param list_to_use: array or other, i.e. np.zeros(10) = array([0., 0., 0., 0., 0., 0., 0., 0., 0., 0. ]
  :param type_to_obtain: int
  :return: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  """
  return list(map(type_to_obtain, list_to_use))

import string
def string_filter(string_to_clean, char_to_keep=""):
    """
    example : "Quest@ è 1na str!nga da~ puli#e&\n" ---> "Quest  1na strnga da pulie"
    :param string_to_clean: str
    :param char_to_keep: ""
    :return: filtered string from any char except ""
    """
    char_kept = set(char_to_keep + string.ascii_letters + string.digits)  # alphabet to keep
    #  comprehension newlist = [expression for item in iterable if condition == True] # the char_k is kept only if it is present in the alphabet
    cleaned_str = ''.join([char_str for char_str in string_to_clean if char_str in char_kept])
    return cleaned_str


def clean_text_for_excel(text):
  return string_filter(text, string.ascii_letters + string.digits + " ")


def obtain_path():
  cwd = os.getcwd()
  path = os.path.join(cwd, f'output_files\\')
  os.makedirs(os.path.dirname(path), exist_ok=True)
  return path



def code_date_format(date_payload, nbits):
    """
    :param date_payload: Dictionary containing day, month, and year components.
    :param nbits: Number of bits for binary representation.
    :return: Binary representation of the date.
    """
    binary_representation = ""

    for component in list(date_payload.keys()): # or ['dd', 'mm', 'yyyy']
        value = date_payload[component] # day of date or month or year
        binary_representation += ''.join( decimal_to_binary_fixed_bits(dec_num=int(digit), nbits=nbits) for digit in value) # comprehension for each day or month or year digit

    return binary_representation

def shift_left(str_bin_in_dec, num_pos):
    return str_bin_in_dec<<num_pos

def shift_right(str_bin_in_dec, num_pos):
    return str_bin_in_dec>>num_pos

def cast_from_list_in_str(date_payload):
    """
    :param date_payload: Dictionary containing day, month, and year components.
    :param nbits: Number of bits for binary representation.
    :return: Binary representation of the date.
    """
    string_representation = ""
    for el in date_payload:
        string_representation += ''.join(str(el))
    return string_representation


def decimal_to_binary_fixed_bits(dec_num, nbits):
    """Converts a decimal number to binary with fixed bits."""
    binary_num = bin(dec_num)[2:]
    return binary_num.zfill(nbits)

import numpy as np
def payload_coder(bit_sequence): # b(x)
    """
    This function codes a payload bits string sequence into a polynomial.
    If the number of bits is N, then the maximum power is N-1

    It must be used with a not reversed string bits sequence
    np.poly example: p1d = np.poly1d([1, 2, 3]) ->  1 x^2 + 2 x + 3

    Use enumerate because:
    bit_sequence = '1100'
    i is incremental
    the tuple is (i, bit) thus: <0, '0'> , <1, '0'>, <2, '1'>, <3, '1'>

    :param bit_sequence (str) : i.e. (10010 11011)
    :return (poly1d object, p(x) ): x^9 + x^6 + x^4 + x^3 +x +1

    The code had been optimized with comprehension instead to keep:
    # coeff_list = []
    # coefficient boolean dispatching
    #for bit in bit_sequence:
    #    if bit == 0:
    #        coeff_list.append(low_state)
    #    else:
     #       coeff_list.append(low_state)

    """
    # N = len(bit_sequence) # number of bits
    # new_bit_sequence = bit_sequence[::-1] # reversed(bit_sequence) # i.e. 011 --> 110

    coeff_list = [low_state if bit == '0' else high_state for bit in bit_sequence]
    #exponents = [i for i, bit in enumerate() if bit == '1']
    pol = np.poly1d(coeff_list, variable='x')
    polynomial_image = np.polynomial.Polynomial(pol.coef[::-1])
    print(f"Polynomial \np(x) = {polynomial_image}")
    return pol
####################################################################################################################
# -------------------------------------- boolean vectors creation --------------------------------------------------
####################################################################################################################

def create_bool_false_array(size):
    """
    :param size: vector dimension
    :return: if size = 2 -> v = [ 1,1]
    """
    return np.zeros(size, dtype=int) # needed to be precise to avoid float values in other code rows

def create_bool_true_array(size):
    """
    :param size: vector dimension
    :return: if size = 2 -> v = [ 1,1]
    """
    return np.ones(size, dtype=int) # needed to be precise to avoid float values in other code rows

####################################################################################################################
# ------------------------------------------- bit complements and casting operation---------------------------------
####################################################################################################################
def one_complement(bit_vec):
    """ Performed by comprehension
    :param bit_vec: i.e. v = [1,0]
    :return: v = [1-1,1-0]=[0,1]
    """
    return [bit-1 if bit==1 else bit+1 for bit in bit_vec]

def bit_complement(bit):
    """ Dummy version
    :param bit: 0 or 1
    :return: 1 or 0
    """
    if bit == 1:
        return 0
    else:
        return 1

def integer_vec_in_str(vector):
    """ Type casting: list of integers --> str
    :param vector: v = [0,1,0,1]. The vector must be list of only integers.
    :return: s = '0101'
    """
    if type(vector) is not list:
        raise ValueError("Invalid format. Make sure the vector argument is list type.")
    else:
        str_to_append = ''
        for el in vector:
            str_to_append += (str(el))
        return str_to_append

def integer_vec_in_str_map(vector):
    """
    map() function applies a given function to each element of an iterable (list, tuple etc.)
    :param vector: v = [0,1,0,1]
    :return: s = '0101'
    """
    if type(vector) is not list:
        raise ValueError("Invalid format. Make sure the vector argument is list type.")
    else:
        return ''.join(map(str, vector))

def function_into_dataframe(abscissa_vector, ordinate_vector):
    """ Useful to obtain a Dataframe from a set of points or a function in a specific domain (unidimensional function)
    :param abscissa_vector: x
    :param ordinate_vector: f(x)
    """
    new_dict = {
        'x': abscissa_vector,
        'f(x)': ordinate_vector
    }
    df = pd.DataFrame.from_dict(new_dict)
    df.rename(columns={"x": "Abscissa", "f(x)": "Ordinates"}, inplace=True) # optional
    return df

def clever_one_complement(bit_vec):
    return [1 - bit for bit in bit_vec] # 1-b = 0 if b=1 (high) or 1-0 = 1 if b=0 (low)

def clever_bit_complement(bit):
    return 1 - bit
####################################################################################################################
#------------------------------------------- Perform endian --------------------------------------------------------
####################################################################################################################
def revmap_integer_vec_in_str(vector):
    """ It reverses MSB with LSB and middle values hence perform the operation endian='big' --> endian='little'
    :param vector: v = [0,1,0,1]
    :return: s = '1010'
    """
    return ''.join(map(str, reversed(vector)))
def rev_integer_vec_in_str(vector):
    """ It reverses MSB with LSB and middle values
    :param vector: v = [0,1,0,1]
    :return: s = '1010'
    """
    str_to_append = ''
    for pos in range(-1, -len(vector)-1):
        str_to_append += (str(vector[pos]))
    return str_to_append

def reverse(st):
    """
    In Python, strings have the property of immutability which means they cannot be mutated or changed.
    :param st: 'abc'
    :return: 'cba'
    """
    st_new = ''
    st_new = st[::-1]
    return st_new

def do_XOR(str_a, str_b):
    """
    A | B | Y
    0   0   0
    1   0   1
    0   1   1
    1   1   0
    :param str_a: bits of A
    :param str_b: bits of B
    :return: A [int or str] xor  B [int or str] --> C [str]
    """
    if len(str_b) != len(str_a):
        raise ValueError("Invalid string bits for compute XOR.")
    else:
        result = ['1' if a_bit != b_bit else '0' for a_bit, b_bit in zip(str_a, str_b)]  # A xor B
        return ''.join(result)

def do_OR(str_a, str_b):
    """
    A | B | Y
    0   0   0
    1   0   1
    0   1   1
    1   1   1
    :param str_a: bits of A
    :param str_b: bits of B
    :return: A [int or str] or  B [int or str] --> C [str]
    """
    if len(str_b) != len(str_a):
        raise ValueError("Invalid string bits for compute XOR.")
    else:
        result = ['1' if (a_bit == 1  or b_bit == 1 ) else '0' for a_bit, b_bit in zip(str_a, str_b)]  # A or B
        return ''.join(result)

def do_AND(str_a, str_b):
    """
    A | B | Y
    0   0   0
    1   0   0
    0   1   0
    1   1   1
    :param str_a: bits of A
    :param str_b: bits of B
    :return: A [int or str] and B [int or str] --> C [str]
    """
    if len(str_b) != len(str_a):
        raise ValueError("Invalid string bits for compute AND.")
    else:
        result = ['1' if (a_bit == '1' and b_bit == '1') else '0' for a_bit, b_bit in zip(str_a, str_b)]  # A and B
        return ''.join(result)

def do_NAND(str_a, str_b):
    """
    A | B | Y
    0   0   1
    1   0   1
    0   1   1
    1   1   0
    :param str_a: bits of A
    :param str_b: bits of B
    :return: A [int or str] nand B [int or str] --> C [str]
    """
    if len(str_b) != len(str_a):
        raise ValueError("Invalid string bits for compute NAND.")
    else:
        result = ['0' if (a_bit == '1' and b_bit == '1') else '1' for a_bit, b_bit in zip(str_a, str_b)]  # A nand B
        return ''.join(result)

def do_NOT(str_a):
    """
    A | Y
    0   1
    1   0
    :param str_a: bit of A
    :return: not A [int or str] --> C [str]
    """
    result = [ '0' if str_a == '1' else '1'  for a_bit  in str_a ]# not A
    # or ---> result = [ bit_complement(bit=a_bit) for a_bit in str_a ]
    return result

def do_NOR(str_a, str_b):
    """
    A | B | Y
    0   0   1
    1   0   0
    0   1   0
    1   1   0
    :param str_a: bits of A
    :param str_b: bits of B
    :return: A [int or str] nor B [int or str] --> C [str]
    """
    if len(str_b) != len(str_a):
        raise ValueError("Invalid string bits for compute NOR.")
    else:
        result = ['0' if (a_bit == '1' or b_bit == '1') else '1' for a_bit, b_bit in zip(str_a, str_b)]  # A nor B
        return ''.join(result)

def bit_sequence_operations():
    str_a = '1010'
    str_b = '1100'

    # Testing XOR
    result_xor = do_XOR(str_a, str_b)
    print(f"{str_a} XOR {str_b} = {result_xor}")

    # Testing OR
    result_or = do_OR(str_a, str_b)
    print(f"{str_a} OR {str_b} = {result_or}")

    # Testing AND
    result_and = do_AND(str_a, str_b)
    print(f"{str_a} AND {str_b} = {result_and}")

    # Testing NAND
    result_nand = do_NAND(str_a, str_b)
    print(f"{str_a} NAND {str_b} = {result_nand}")

    # Testing NOT
    result_not_a = do_NOT(str_a)
    print(f"NOT {str_a} = {''.join(result_not_a)}")

    # Testing NOR
    result_nor = do_NOR(str_a, str_b)
    print(f"{str_a} NOR {str_b} = {result_nor}")


def derivative(y, x, der_len):
   """Calculates the derivative dy/dx, using a centered difference method.
   https://en.wikipedia.org/wiki/Euler_method
   """
   derivative_out = []  # vector of derivative values
   array_len = len(y)
   for index in range(array_len):
      if index < der_len or index >= array_len - der_len:
         derivative_out.append(0)
      else:
         i2 = index + der_len
         i1 = index  # index - der_len
         delta_x = x[i2] - x[i1]  # dx = (x0 + h) - (x0) = h = delta_x = der_len
         if delta_x == 0:
            derivative_out.append(derivative_out[index - 1])
         else:
            derivative = (y[i2] - y[i1]) / delta_x  # dy = y[index + der_len] - y[index] = f(x0 + h) - f(x0) = y1 - y0
            derivative_out.append(derivative)
   return derivative_out


def normalization(df, feature_to_normalize, normalization_factor):
   """ Consider that it's Normalization + shift
   :param df: ORIGINAL dataframe
   :param feature_to_normalize: i.e. Frequency_ABS (absolute measured) to normalize
   :param normalization_factor:  a mean value
   :return: new dataframe
   """
   if feature_to_normalize not in df.columns:
      raise ValueError(f"Selected column'{feature_to_normalize}' does not exist in the DataFrame.")
   new_column_name = f"{feature_to_normalize}_normalized"
   df[new_column_name] = ((df[feature_to_normalize] - normalization_factor) / normalization_factor) * 1e06  # ( (meas_f-ref_f)/(ref_f)*1e06 )
   return df


####################################################################################################################
# ------------------------------------- Parsing support functions ------------------
####################################################################################################################
def split_datetime_format(timestamp):
	"""
	@param timestamp: i.e. QXDM's timestamp: "22:21:58.906042"
	@return: seconds
	"""
	timelist = timestamp.split(":") # expected ['22', '21', '58.906042']
	time = MyTime(hour_time=int(timelist[0]), min_time=int(timelist[1]), sec_time=round(float(timelist[2]),2))
	return time.convert_time_in_seconds()


class MyTime(object):
	def __init__(self, sec_time=0, min_time=0, hour_time=0.0):
		""" QXDM timestamp sample with regex pattern -> time_str = '00:01:54.384818'
		@param seconds: 54.384818
		@param minutes: 1
		@param hours: 0
		"""
		self.hours = hour_time
		self.minutes = min_time
		self.seconds =sec_time

	# --------------------------- SETTER METHODS --------------------------
	def set_h_min(self, vh, vm, vs):
		"""
		@param vh: hours value
		@param vm: minutes value
		@param vs: seconds value
		"""
		if isinstance(vh, int) and isinstance(vm, int) and isinstance(vs, float):
			self.hours = vh
			self.minutes = vm
			self.seconds = vs
		else:
			raise ValueError("Value should be an integer")  # NOT LEGAL VALUE

	def convert_time_in_seconds(self):
		return round(self.seconds, 2) + ( self.minutes * N_sec_in_1_min + self.hours * N_sec_in_1_hour )

####################################################################################################################

# test for Time object (useful for QXDM)
if __name__ == '__main__':
	timestamp_samples = ['00:02:47.085000', '02:13:23.572709', '22:21:58.906042']
	for el in timestamp_samples:
		print(f"QXDM LOG [{el}] -> {split_datetime_format(timestamp=el)} seconds")

# test for bits subroutines
if __name__ == "__main__":
    bit_sequence_operations()



# test for dataframe subroutines
if __name__ == '__main__':
    #print(adjust_path())
    #p = path_processing()
    # Load the MNIST digit data.
    #df = generate_dataframe(dataset_name)
    # to review
    #X_train, X_test, y_train, y_test = train_test_split(df, y, test_size=0.3)
    #r, c = obtain_size(df=df)
    #print(f"Dataframe rows -> {r}\nDataframe cols -> {c}")
    #print(type(df))
    # example of XOR
    pass


